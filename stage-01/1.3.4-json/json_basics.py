# Topic: 1.3.4 JSON
# Run: uv run stage-01/1.3.4-json/json_basics.py
# Use case: read an API reply, save settings to a file, clean an LLM reply
import json
import tempfile
from pathlib import Path

# 1. JSON text -> Python (loads = load string)
text = '{"name": "Ravi", "skills": ["python", "sql"], "address": {"city": "Chennai"}, "active": true, "boss": null}'
data = json.loads(text)
print(data["name"], data["skills"][0], data["address"]["city"], data["active"], data["boss"])

# 2. Python -> JSON text (dumps = dump string). indent makes it readable.
print(json.dumps({"id": 1, "tags": ["a", "b"], "ok": False}, indent=2))

# 3. File: write and read
path = Path(tempfile.gettempdir()) / "settings.json"
path.write_text(json.dumps({"theme": "dark", "retries": 3}), encoding="utf-8")
print("From file:", json.loads(path.read_text(encoding="utf-8")))


# 4. LLM replies often come inside ```json ... ``` fences. Clean first, then parse.
def parse_llm_json(reply: str) -> dict | None:
    cleaned = reply.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return None  # caller can retry the LLM


print(parse_llm_json('```json\n{"answer": 42}\n```'))
print(parse_llm_json("Sure! Here is your JSON: {oops"))
