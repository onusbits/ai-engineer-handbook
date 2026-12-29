# Topic: 3.1.3 Tokens - count tokens and estimate cost before you call.
# Run: uv run stage-03/3.1.3-tokens/count_tokens.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import MODEL, client

PRICE_IN, PRICE_OUT = 0.30, 2.50   # USD per 1M tokens (example, check current pricing)

for text in ["Book a room", "Book a room for two adults on Friday", "நாளை ஒரு அறை வேண்டும்"]:
    n = client().models.count_tokens(model=MODEL, contents=text).total_tokens
    print(f"{n:>3} tokens | {len(text):>2} chars | {text}")

# cost = input tokens x input price + output tokens x output price
tin, tout, calls = 1200, 300, 10_000
cost = (tin * PRICE_IN + tout * PRICE_OUT) / 1_000_000 * calls
print(f"{calls} calls/day -> about ${cost:.2f} per day")
