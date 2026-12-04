import os
import csv
import uuid
from langgraph.types import Command
from pydantic import ValidationError
from graph import graph, StudioBooking

TEST_CSV = "data/bookings.csv"


def count_csv_rows(path: str = TEST_CSV) -> int:
    """Return number of data rows in the target CSV file (excluding header)."""
    if not os.path.exists(path):
        return 0
    with open(path, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
        return max(0, len(rows) - 1) if rows else 0


def test_yes_approval_path():
    """Test full YES approval flow: StateGraph reaches operations and saves row."""
    initial_rows = count_csv_rows()
    thread_id = f"test-yes-{uuid.uuid4()}"
    config = {"configurable": {"thread_id": thread_id}}

    msg = "I am Rohan, 2 plant repotting sessions for tomorrow"
    result = graph.invoke({"message": msg}, config)

    # 1. Assert graph paused at human interrupt
    assert "__interrupt__" in result, "Graph must pause at owner_approval with __interrupt__"
    interrupt_payload = result["__interrupt__"][0].value
    booking = interrupt_payload.get("booking")

    assert booking["name"] == "Rohan"
    assert booking["service"] == "plant repotting"
    assert booking["qty"] == 2
    assert booking["total"] == 1500

    # 2. Resume with "yes"
    resumed_result = graph.invoke(Command(resume="yes"), config)

    # 3. Assert reply and CSV row count increased by exactly 1
    assert "Confirmed, Rohan!" in resumed_result["reply"]
    assert "Total: Rs 1500" in resumed_result["reply"]

    final_rows = count_csv_rows()
    assert final_rows == initial_rows + 1, f"Expected 1 new row, got {final_rows - initial_rows}"
    print(" [PASS] test_yes_approval_path succeeded!")


def test_no_decline_path():
    """Test full NO rejection flow: StateGraph reaches decline and does NOT save row."""
    initial_rows = count_csv_rows()
    thread_id = f"test-no-{uuid.uuid4()}"
    config = {"configurable": {"thread_id": thread_id}}

    msg = "I am Divya, 1 terrarium workshop for Friday"
    result = graph.invoke({"message": msg}, config)

    # 1. Assert graph paused at human interrupt
    assert "__interrupt__" in result, "Graph must pause at owner_approval"
    interrupt_payload = result["__interrupt__"][0].value
    booking = interrupt_payload.get("booking")
    assert booking["name"] == "Divya"
    assert booking["service"] == "terrarium workshop"

    # 2. Resume with "no"
    resumed_result = graph.invoke(Command(resume="no"), config)

    # 3. Assert decline reply and no new rows added
    assert "cannot confirm this booking" in resumed_result["reply"]
    final_rows = count_csv_rows()
    assert final_rows == initial_rows, f"No rows should be added on decline, but rows changed from {initial_rows} to {final_rows}"
    print(" [PASS] test_no_decline_path succeeded!")


def test_pydantic_invalid_service_rejected():
    """Test that invalid services fail Pydantic validation before owner is asked."""
    try:
        StudioBooking(
            name="Aditya",
            service="tree logging",
            qty=1,
            date="tomorrow",
        )
        assert False, "Pydantic should have raised ValidationError for invalid service"
    except ValidationError:
        print(" [PASS] test_pydantic_invalid_service_rejected succeeded!")


if __name__ == "__main__":
    print("\n--- Running Day 7 Approval Graph Automated Tests ---")
    test_pydantic_invalid_service_rejected()
    test_yes_approval_path()
    test_no_decline_path()
    print("\nAll automated tests passed successfully!\n")
