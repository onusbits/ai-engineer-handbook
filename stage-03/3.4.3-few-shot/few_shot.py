# Topic: 3.4.3 Few-shot prompting - show 3-4 examples, the model copies the pattern.
# Run: uv run stage-03/3.4.3-few-shot/few_shot.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import ask

EXAMPLES = [
    ("Room AC not working", "maintenance"),
    ("Charged twice on my card", "payment"),
    ("Need late checkout", "request"),
    ("Where is the pool?", "info"),       # include a variety, not 4 of the same label
]


def build_prompt(text):
    shots = "\n".join(f"Ticket: {t}\nLabel: {l}" for t, l in EXAMPLES)
    return f"Label the ticket with one word.\n\n{shots}\n\nTicket: {text}\nLabel:"


print(build_prompt("Towels are missing"))
print("->", ask(build_prompt("Towels are missing"), temperature=0, max_tokens=10)[0].strip())
