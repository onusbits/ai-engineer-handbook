# Topic: 3.4.4 Structured context - label every part of the context.
# Run: uv run stage-03/3.4.4-structured-context/xml_context.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import ask

def build_context(question, policies, user):
    docs = "\n".join(f'<doc id="{i}">{p}</doc>' for i, p in enumerate(policies, 1))
    return f"""<instructions>
Answer using only <docs>. Cite the doc id like [1]. If missing, say "not found".
</instructions>
<user>{user}</user>
<docs>
{docs}
</docs>
<question>{question}</question>"""


prompt = build_context(
    "What is the check-in time?",
    ["Check-in is from 2 PM.", "Checkout is before 11 AM."],
    "Guest, Gold member")
print(prompt)
print("->", ask(prompt, temperature=0, max_tokens=60)[0])
