# Topic: 3.4.8 Long-context strategies - split, summarize each part, then combine.
# Run: uv run stage-03/3.4.8-long-context/long_ctx.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import ask


def split_text(text, size=400, overlap=50):
    step = size - overlap
    return [text[i:i + size] for i in range(0, len(text), step)]


def map_reduce(text):
    parts = split_text(text)
    # map: summarize every part
    notes = [ask("Summarize in one line:\n" + p, max_tokens=60)[0].strip() for p in parts]
    # reduce: combine the small notes
    return ask("Combine into 3 bullet points:\n" + "\n".join(notes), max_tokens=150)[0]


doc = ("The hotel has 120 rooms. Check-in is at 2 PM. " * 30) + ("Refunds take 7 days. " * 30)
print("parts:", len(split_text(doc)))
print(map_reduce(doc))
# Put the most important instructions at the start or end. Middle text gets ignored more.
