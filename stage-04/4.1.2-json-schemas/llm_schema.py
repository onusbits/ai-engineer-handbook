"""Lesson 4.1.2 - JSON schema from a Pydantic model, used with Gemini."""
from typing import Literal, Optional

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, ConfigDict, Field

load_dotenv()  # reads GEMINI_API_KEY from .env


class Booking(BaseModel):
    """Schema for the reply. Extra fields are not allowed."""

    model_config = ConfigDict(extra="forbid")

    name: str
    room: Literal["single", "double"]
    guests: Optional[int] = Field(
        description=(
            "Number of guests. Set it only if the user states a number, "
            "otherwise null. Do not infer it from the room type."
        ),
    )  # integer or null


client = genai.Client()  # uses GEMINI_API_KEY from the environment

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Book a single room for Priya.",
    response_format=Booking.model_json_schema(),  # Pydantic -> JSON schema
)

# Validate the reply with the same model; raises an error if it does not match.
booking = Booking.model_validate_json(interaction.output_text)
print(booking.model_dump_json(indent=2))
