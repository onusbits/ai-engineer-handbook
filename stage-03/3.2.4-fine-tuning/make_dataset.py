# Topic: 3.2.4 Fine-tuning - the dataset work comes first.
# Run: uv run stage-03/3.2.4-fine-tuning/make_dataset.py
import json
import random
from pathlib import Path

raw = [
    ("My room payment failed", "payment"), ("Book a room for Friday", "booking"),
    ("Card was charged twice", "payment"), ("Need a table for 4 tonight", "booking"),
    ("Refund not received", "payment"), ("Reserve a suite next week", "booking"),
    ("Invoice is wrong", "payment"), ("Any rooms free on Monday?", "booking"),
    ("Payment link expired", "payment"), ("Book two rooms for Sunday", "booking"),
]

# 1. clean: strip spaces, drop duplicates
seen, rows = set(), []
for text, label in raw:
    t = text.strip()
    if t.lower() not in seen:
        seen.add(t.lower())
        rows.append({"input": t, "output": label})

# 2. split 60 / 20 / 20 (fixed seed so it is repeatable)
random.Random(42).shuffle(rows)
n = len(rows)
parts = {"train": rows[: int(n * .6)], "val": rows[int(n * .6): int(n * .8)], "test": rows[int(n * .8):]}

# 3. write JSONL, one example per line
out = Path(__file__).parent / "data"
out.mkdir(exist_ok=True)
for name, items in parts.items():
    (out / f"{name}.jsonl").write_text("\n".join(json.dumps(r) for r in items) + "\n")
    print(name, len(items))
