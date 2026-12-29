# Topic: 3.4.6 Context compression - summarize old turns, keep recent ones.
# Run: uv run stage-03/3.4.6-context-compression/compress.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import ask

KEEP_LAST = 2


def compress(history):
    if len(history) <= KEEP_LAST:
        return history
    old, recent = history[:-KEEP_LAST], history[-KEEP_LAST:]
    text = "\n".join(f"{t['role']}: {t['content']}" for t in old)
    summary, _ = ask("Summarize in 2 lines. Keep names, dates, numbers.\n" + text, max_tokens=100)
    return [{"role": "system", "content": "Earlier summary: " + summary.strip()}] + recent


history = [
    {"role": "user", "content": "I am Asha, I need a room for 2 on 12 Dec."},
    {"role": "assistant", "content": "Sure. Sea view or garden view?"},
    {"role": "user", "content": "Sea view, and a late checkout."},
    {"role": "assistant", "content": "Noted. Anything else?"},
    {"role": "user", "content": "What was my date again?"},
]
for turn in compress(history):
    print(turn["role"], "|", turn["content"])
