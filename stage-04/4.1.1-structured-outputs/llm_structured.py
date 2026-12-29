"""Lesson 4.1.1 - structured output with Gemini (Interactions API)."""
from typing import Literal, Optional

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()  # reads GEMINI_API_KEY from .env


class Booking(BaseModel):
    """The JSON shape we want back."""

    name: str
    guests: Optional[int]  # integer or null
    room: Literal["single", "double"]


client = genai.Client()  # picks up GEMINI_API_KEY from the environment

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Arun needs a double room for two people.",
    response_format=Booking.model_json_schema(),
)

# Validate the model's JSON against our schema.
booking = Booking.model_validate_json(interaction.output_text)
print(booking.model_dump_json(indent=2))
