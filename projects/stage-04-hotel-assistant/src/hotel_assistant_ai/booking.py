import time
from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from hotel_assistant_ai.usage import log_usage

MAX_GUESTS = {"single": 1, "double": 2}  # hotel vidhi (dummy)


class Booking(BaseModel):
    """Booking details taken from a user's message."""

    model_config = ConfigDict(extra="forbid")  # extra fields venaam
    room: Literal["single", "double"] | None = Field(
        description="Room type only if stated, else null."
    )
    guests: int | None = Field(description="Guest count only if stated.")
    check_in: date | None = Field(description="Check-in date, else null.")


def extract_booking(client, model: str, message: str, today: date) -> Booking:
    start = time.perf_counter()
    reply = client.interactions.create(
        model=model,
        input=message,
        system_instruction=(
            f"Extract booking details. Today is {today.isoformat()}. "
            "Use null for anything the user did not say. Do not guess."
        ),
        response_format={  # indha shape-la dhaan badhil venum
            "type": "text",
            "mime_type": "application/json",
            "schema": Booking.model_json_schema(),
        },
    )
    log_usage("booking", model, getattr(reply, "usage", None), start)
    if reply.status != "completed":
        raise RuntimeError(f"Extraction not completed: {reply.status}")
    # JSON-a validate panni Booking object aakkum
    return Booking.model_validate_json(reply.output_text)


def check_booking(booking: Booking, today: date) -> list[str]:
    """Business rules. An empty list means the draft is fine."""
    problems = []
    if booking.room is None:
        problems.append("room type is missing")
    if booking.guests is None:
        problems.append("guest count is missing")
    elif booking.guests < 1:
        problems.append("guest count must be at least 1")
    elif booking.room and booking.guests > MAX_GUESTS[booking.room]:
        problems.append(f"too many guests for a {booking.room} room")
    if booking.check_in is None:
        problems.append("check-in date is missing")
    elif booking.check_in < today:
        problems.append("check-in date is in the past")
    return problems