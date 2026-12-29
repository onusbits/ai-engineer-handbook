"""Episodic memory: past cases (enna nadandhuchu, enna panninom, result enna) episodes.json-la."""
import json
from datetime import date
from pathlib import Path

EPISODES_FILE = Path(__file__).parent / "episodes.json"
SEED = [  # practice-kaaga mudhal run-la create aagum
    {"date": "2026-10-03", "summary": "Guest in room 201 complained the AC was noisy at night.",
     "action": "Moved the guest to room 301 and sent a free breakfast voucher.", "outcome": "Guest was happy."},
    {"date": "2026-11-12", "summary": "Guest complained the Wi-Fi was slow in the room.",
     "action": "Restarted the floor router and offered a Wi-Fi extender.", "outcome": "Fixed in 20 minutes."},
]


def _load():
    if not EPISODES_FILE.exists():
        EPISODES_FILE.write_text(json.dumps(SEED, indent=2), encoding="utf-8")
    return json.loads(EPISODES_FILE.read_text(encoding="utf-8"))


def recall_episodes(topic):
    # topic words episode-la irundhaa match (simple); real-la embeddings use pannalaam
    words = [w[:4] for w in topic.lower().split() if len(w) > 2]     # first 4 letters: noise ~ noisy
    found = [e for e in _load() if any(w in (e["summary"] + e["action"]).lower() for w in words)]
    return {"episodes": found} if found else {"episodes": [], "note": "no similar past case"}


def log_episode(summary, action, outcome):
    episodes = _load()
    episodes.append({"date": str(date.today()), "summary": summary, "action": action, "outcome": outcome})
    EPISODES_FILE.write_text(json.dumps(episodes, indent=2), encoding="utf-8")
    return {"logged": summary, "total_episodes": len(episodes)}


DECLARATIONS = [
    {
        "type": "function",
        "name": "recall_episodes",
        "description": "Find past hotel cases similar to a topic, with what was done and the outcome.",
        "parameters": {
            "type": "object",
            "properties": {"topic": {"type": "string", "description": "Short keywords, for example: AC noise"}},
            "required": ["topic"],
        },
    },
    {
        "type": "function",
        "name": "log_episode",
        "description": "Save a finished case: what happened, what was done and the outcome.",
        "parameters": {
            "type": "object",
            "properties": {
                "summary": {"type": "string"},
                "action": {"type": "string"},
                "outcome": {"type": "string"},
            },
            "required": ["summary", "action", "outcome"],
        },
    },
]

FUNCTIONS = {"recall_episodes": recall_episodes, "log_episode": log_episode}
