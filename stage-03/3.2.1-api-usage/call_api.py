# Topic: 3.2.1 API usage - settings, usage numbers, and a safe retry.
# Run: uv run stage-03/3.2.1-api-usage/call_api.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

import time

from genai_common import ask


def call_with_retry(prompt, attempts=3):
    for i in range(attempts):
        try:
            return ask(prompt, system="Answer in one short sentence.",
                       temperature=0.0, max_tokens=60)
        except Exception as e:                  # real code: catch only 429 / 5xx
            if i == attempts - 1:
                raise
            wait = 2 ** i                       # 1s, 2s, 4s ...
            print(f"retry {i + 1} after {wait}s: {type(e).__name__}")
            time.sleep(wait)


text, usage = call_with_retry("What is check-in time at most hotels?")
print(text)
print("input tokens :", usage.prompt_token_count)
print("output tokens:", usage.candidates_token_count)
# Log these two numbers per request. That is how you track cost.
