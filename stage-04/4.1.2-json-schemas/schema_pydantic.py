"""Pydantic demo: model -> JSON schema, and validation (no API needed)."""
import json
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, ValidationError


class Booking(BaseModel):
    """Booking schema. Extra fields are not allowed."""

    model_config = ConfigDict(extra="forbid")

    name: str
    room: Literal["single", "double"]
    guests: Optional[int]  # integer or null


# 1. The JSON schema generated from the model.
print(json.dumps(Booking.model_json_schema(), indent=2))

# 2. One good and one bad example.
examples = {
    "good": {"name": "Arun", "room": "double", "guests": 2},
    "bad": {"name": "Arun", "room": "suite", "guests": "two", "age": 30},
}
for label, data in examples.items():
    try:
        print(f"\n{label}: VALID -> {Booking.model_validate(data)}")
    except ValidationError as exc:
        print(f"\n{label}: INVALID")
        for error in exc.errors():
            print(f"  - {'.'.join(map(str, error['loc']))}: {error['msg']}")
