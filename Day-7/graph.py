from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, SERVICES, save_booking, FallbackStructuredExtractor


# -------------------------------------------------------------
# 1. Pydantic Hand-off Schema
# -------------------------------------------------------------
class StudioBooking(BaseModel):
    """A plant-care or terrarium workshop booking taken from a customer's message."""
    name: str = Field(description="Customer's first name")
    service: Literal["terrarium workshop", "plant repotting", "soil health check"] = Field(
        description="Studio service from our catalog"
    )
    qty: int = Field(description="Number of plants or seats to book", ge=1)
    date: str = Field(description="Appointment date as stated by customer")
    express: bool = Field(default=False, description="True if customer requested same-day priority service")


# -------------------------------------------------------------
# 2. Graph State
# -------------------------------------------------------------
class StudioState(TypedDict, total=False):
    message: str      # Customer's raw chat message
    booking: dict     # Clean structured draft prepared by Intake
    approved: bool    # Decision recorded by the Owner Approval node
    reply: str        # Final message back to customer


# -------------------------------------------------------------
# 3. Structured Extractor Configuration
# -------------------------------------------------------------
if llm is not None:
    extractor = llm.with_structured_output(StudioBooking)
else:
    extractor = FallbackStructuredExtractor(StudioBooking)


# -------------------------------------------------------------
# 4. Graph Nodes
# -------------------------------------------------------------
def intake(state: StudioState) -> dict:
    """Intake & Reception Node: Parses customer request and prepares a priced draft booking."""
    booking_obj = extractor.invoke(state["message"])
    booking_dict = booking_obj.model_dump()

    unit_price = SERVICES.get(booking_dict["service"], 0)
    booking_dict["total"] = unit_price * booking_dict["qty"]

    return {"booking": booking_dict}


def owner_approval(state: StudioState) -> dict:
    """Owner Approval Node: Pauses execution and requests authorization from the studio owner."""
    booking_info = state.get("booking", {})
    decision = interrupt({
        "question": "Approve this studio booking?",
        "booking": booking_info,
    })
    is_approved = str(decision).strip().lower() in ("yes", "y", "approve", "approved", "true")
    return {"approved": is_approved}


def operations(state: StudioState) -> dict:
    """Operations Node: Records confirmed bookings and returns customer confirmation."""
    b = state.get("booking", {})
    save_booking(b)
    service_name = b.get("service", "service")
    return {
        "reply": f"Confirmed, {b['name']}! {b['qty']} x {service_name} scheduled for {b['date']}. Total: Rs {b['total']}."
    }


def decline(state: StudioState) -> dict:
    """Decline Node: Rejection response when owner does not approve."""
    b = state.get("booking", {})
    customer_name = b.get("name", "Customer")
    return {
        "reply": f"Sorry {customer_name}, we cannot confirm this booking right now. Our studio coordinator will contact you shortly."
    }


# -------------------------------------------------------------
# 5. Conditional Routing Logic
# -------------------------------------------------------------
def after_approval(state: StudioState) -> str:
    """Route to operations on approval; route to decline on rejection."""
    return "operations" if state.get("approved", False) else "decline"


# -------------------------------------------------------------
# 6. Graph Assembly & Compilation
# -------------------------------------------------------------
builder = StateGraph(StudioState)

builder.add_node("intake", intake)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "intake")
builder.add_edge("intake", "owner_approval")
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"},
)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

# Compile with InMemorySaver to persist state across interrupts
graph = builder.compile(checkpointer=InMemorySaver())
