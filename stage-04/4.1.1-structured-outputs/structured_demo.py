"""Structured output demo: validate fake model replies (no API needed)."""
import json

# Fake model replies: the first is invalid, the second is valid.
REPLIES = [
    'Sure! {"name": "Arun", "guests": "two"}',
    '{"name": "Arun", "guests": 2, "room": "double"}',
]


def validate(reply: str) -> dict:
    """Return the parsed data, or raise ValueError with the reason."""
    # 1. Must be pure JSON (no extra text around it).
    try:
        data = json.loads(reply)
    except json.JSONDecodeError as exc:
        raise ValueError(f"not valid JSON ({exc.msg})") from exc

    # 2. Must have the right fields and types.
    if not isinstance(data.get("name"), str):
        raise ValueError("name must be a string")
    guests = data.get("guests")
    # bool is a subclass of int in Python, so reject it explicitly.
    if not isinstance(guests, int) or isinstance(guests, bool):
        raise ValueError("guests must be an integer")

    # 3. Must follow the business rules.
    if data.get("room") not in ("single", "double"):
        raise ValueError("room must be 'single' or 'double'")
    if not 1 <= guests <= 4:
        raise ValueError("guests must be between 1 and 4")
    return data


def main() -> None:
    for attempt, reply in enumerate(REPLIES, start=1):
        try:
            data = validate(reply)
        except ValueError as exc:
            print(f"Reply {attempt} rejected: {exc}")
            continue  # try the next reply
        print(f"Reply {attempt} accepted: {data}")
        return
    print("No valid reply found.")


if __name__ == "__main__":
    main()
