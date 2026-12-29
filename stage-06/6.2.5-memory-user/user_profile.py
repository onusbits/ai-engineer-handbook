"""User memory: ovvoru guest-ku thani profile (profiles.json). Guest sonna 'forget' pannum."""
import json
from pathlib import Path

PROFILES_FILE = Path(__file__).parent / "profiles.json"
CURRENT = {"guest_id": None}           # run file guest id-a inga set pannum; tools adhai use pannum


def _all():
    return json.loads(PROFILES_FILE.read_text(encoding="utf-8")) if PROFILES_FILE.exists() else {}


def load_profile(guest_id):
    return _all().get(guest_id, {})


def update_profile(key, value):
    # indha guest-oda profile-lae mattum maatrum (vera guest-a thodaadhu)
    profiles = _all()
    profiles.setdefault(CURRENT["guest_id"], {})[key] = value
    PROFILES_FILE.write_text(json.dumps(profiles, indent=2), encoding="utf-8")
    return {"updated": {key: value}}


def forget(key):
    profiles = _all()
    removed = profiles.get(CURRENT["guest_id"], {}).pop(key, None)
    PROFILES_FILE.write_text(json.dumps(profiles, indent=2), encoding="utf-8")
    return {"forgotten": key} if removed is not None else {"error": f"nothing saved for {key}"}


DECLARATIONS = [
    {
        "type": "function",
        "name": "update_profile",
        "description": "Save or change one guest preference, for example food=vegetarian or room=quiet.",
        "parameters": {
            "type": "object",
            "properties": {"key": {"type": "string"}, "value": {"type": "string"}},
            "required": ["key", "value"],
        },
    },
    {
        "type": "function",
        "name": "forget",
        "description": "Delete one saved guest preference when the guest asks to forget it.",
        "parameters": {
            "type": "object",
            "properties": {"key": {"type": "string", "description": "Preference name, for example food"}},
            "required": ["key"],
        },
    },
]

FUNCTIONS = {"update_profile": update_profile, "forget": forget}
