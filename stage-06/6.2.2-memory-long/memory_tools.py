"""Long-term memory tools: facts memory.json-la save aagum; next run-lum irukkum."""
import json
from pathlib import Path

MEMORY_FILE = Path(__file__).parent / "memory.json"


def _load():
    return json.loads(MEMORY_FILE.read_text(encoding="utf-8")) if MEMORY_FILE.exists() else []


def save_memory(fact):
    memories = _load()
    if fact not in memories:                       # duplicate save aagaadhu
        memories.append(fact)
        MEMORY_FILE.write_text(json.dumps(memories, indent=2), encoding="utf-8")
    return {"saved": fact, "total_memories": len(memories)}


def recall_memories():
    return {"memories": _load()}


DECLARATIONS = [
    {
        "type": "function",
        "name": "save_memory",
        "description": "Save one short, useful, long-lasting fact about the guest, such as a room preference. Do not save one-time details.",
        "parameters": {
            "type": "object",
            "properties": {"fact": {"type": "string", "description": "One short sentence"}},
            "required": ["fact"],
        },
    },
    {
        "type": "function",
        "name": "recall_memories",
        "description": "Get everything saved about the guest. Call this before suggesting rooms or services.",
        "parameters": {"type": "object", "properties": {}},
    },
]

FUNCTIONS = {"save_memory": save_memory, "recall_memories": recall_memories}
