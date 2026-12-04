import csv
import os
import re
from dotenv import load_dotenv

# Load secret environment variables from .env
load_dotenv()

# Service catalog and pricing in rupees
SERVICES = {
    "terrarium workshop": 1600,
    "plant repotting": 750,
    "soil health check": 400,
}


def save_booking(booking: dict, path: str = "data/bookings.csv") -> None:
    """Append one approved studio booking to the records CSV file."""
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    is_new = not os.path.exists(path) or os.path.getsize(path) == 0
    fieldnames = ["name", "service", "qty", "date", "express", "total"]

    record = {
        "name": booking.get("name", ""),
        "service": booking.get("service", ""),
        "qty": booking.get("qty", 1),
        "date": booking.get("date", ""),
        "express": bool(booking.get("express", False)),
        "total": booking.get("total", 0),
    }

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if is_new:
            writer.writeheader()
        writer.writerow(record)


class FallbackStructuredExtractor:
    """Fallback extractor when Groq API key is a placeholder or offline."""

    def __init__(self, schema):
        self.schema = schema

    def invoke(self, message: str):
        msg = message.lower()

        # Extract quantity (plants or workshop seats)
        qty_match = re.search(r"(\d+)\s*(plant|plants|pot|pots|seat|seats|session|sessions|x)?", msg)
        qty = int(qty_match.group(1)) if qty_match else 1

        # Detect studio service
        service = None
        for s in SERVICES:
            if s in msg:
                service = s
                break
        if not service:
            if "terrarium" in msg or "workshop" in msg:
                service = "terrarium workshop"
            elif "repot" in msg:
                service = "plant repotting"
            elif "soil" in msg or "check" in msg:
                service = "soil health check"
            else:
                # Let Pydantic validation raise ValidationError for unsupported services
                service = "unknown"

        # Detect customer name
        name = "Customer"
        name_match = re.search(r"(?:i am|i'm|name is|this is)\s+([a-zA-Z]+)", msg, re.IGNORECASE)
        if name_match:
            name = name_match.group(1).capitalize()
        else:
            first_word = message.strip().split()[0].rstrip(",.!")
            if first_word.isalpha() and first_word.lower() not in ("hi", "hello", "hey", "book", "need", "i"):
                name = first_word.capitalize()

        # Detect appointment date
        date_match = re.search(
            r"(?:for|on|by)\s+([0-9]{1,2}(?:st|nd|rd|th)?\s+[a-zA-Z]+|[a-zA-Z]+\s+[0-9]{1,2}|tomorrow|today|friday|monday|tuesday|wednesday|thursday|saturday|sunday)",
            msg,
            re.IGNORECASE,
        )
        date = date_match.group(1) if date_match else "Tomorrow"

        # Detect same-day priority request
        express = "express" in msg or "same-day" in msg or "priority" in msg or "urgent" in msg

        return self.schema(
            name=name,
            service=service,
            qty=qty,
            date=date,
            express=express,
        )


# Initialize ChatGroq LLM when a valid API key is present
groq_api_key = os.getenv("GROQ_API_KEY", "")
is_real_key = bool(groq_api_key and not groq_api_key.startswith("gsk_your_groq"))

if is_real_key:
    try:
        from langchain_groq import ChatGroq
        llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)
    except Exception:
        llm = None
else:
    llm = None
