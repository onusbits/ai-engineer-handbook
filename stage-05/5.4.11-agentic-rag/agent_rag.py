import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, retrieve  # noqa: E402

MAX_STEPS = 4                          # agent endless-a ottaama irukka limit
NO_ANSWER = "I do not know based on the resume."

# JSON-la { } irukkaradhaala f-string illa; __Q__, __NOTES__-a replace pannuvom
TEMPLATE = """You answer questions about a resume. Choose ONE action and reply only with JSON.
{"action": "search", "query": "..."}   to look in the resume
{"action": "answer", "text": "..."}    when you have enough information, or must say you do not know

Question: __Q__

Notes so far:
__NOTES__"""

question = sys.argv[1] if len(sys.argv) > 1 else "Which project used React, and what did the candidate do there?"
notes = []

for step in range(1, MAX_STEPS + 1):
    # step 1: LLM adutha action-a mudivu pannum
    prompt = TEMPLATE.replace("__Q__", question).replace("__NOTES__", "\n".join(notes) or "(nothing yet)")
    reply = ask(prompt)
    try:
        action = json.loads(reply[reply.index("{"): reply.rindex("}") + 1])
    except ValueError:
        raise SystemExit(f"Action puriyala: {reply}")
    print(f"Step {step}: {action}")

    if action.get("action") == "answer":
        raise SystemExit(action.get("text", NO_ANSWER))

    # step 2: search action-a code-lae nadathu; result-a notes-la serthu
    found = retrieve(action.get("query", question), k=3)
    notes.append(f"Search {action.get('query')!r}: " + (" | ".join(c["text"][:150] for c in found) or "no results"))

print(NO_ANSWER)                       # step 3: limit-ku mela pochchu
