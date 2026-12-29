"""JSON schema demo: a tiny schema checker using only the standard library."""

# The schema: all fields required, no extra fields allowed.
SCHEMA = {
    "name": {"type": "string"},
    "room": {"enum": ["single", "double"]},
    "guests": {"type": ["integer", "null"]},
    "extras": {"type": "array", "items": {"type": "string"}},
}

# Map JSON type names to Python types (bool is excluded for integers below).
TYPES = {"string": str, "integer": int, "null": type(None), "array": list}


def is_type(value, json_type: str) -> bool:
    if json_type == "integer" and isinstance(value, bool):
        return False  # True/False are not integers in JSON
    return isinstance(value, TYPES[json_type])


def check(data: dict) -> list[str]:
    """Return a list of error messages (empty list means valid)."""
    errors = []
    for field in SCHEMA:
        if field not in data:
            errors.append(f"{field}: missing")
    for field in data:
        if field not in SCHEMA:
            errors.append(f"{field}: extra field not allowed")

    for field, rule in SCHEMA.items():
        if field not in data:
            continue
        value = data[field]
        if "enum" in rule and value not in rule["enum"]:
            errors.append(f"{field}: must be one of {rule['enum']}")
        if "type" in rule:
            allowed = rule["type"] if isinstance(rule["type"], list) else [rule["type"]]
            if not any(is_type(value, t) for t in allowed):
                errors.append(f"{field}: must be {' or '.join(allowed)}")
            elif rule["type"] == "array":
                for i, item in enumerate(value):
                    if not is_type(item, rule["items"]["type"]):
                        errors.append(f"{field}[{i}]: must be {rule['items']['type']}")
    return errors


def main() -> None:
    good = {"name": "Arun", "room": "double", "guests": None, "extras": ["wifi"]}
    bad = {"name": "Arun", "room": "suite", "guests": "two", "extras": ["wifi", 5], "age": 30}
    for label, example in (("good", good), ("bad", bad)):
        errors = check(example)
        print(f"{label}: {'VALID' if not errors else 'INVALID'}")
        for error in errors:
            print(f"  - {error}")


if __name__ == "__main__":
    main()
