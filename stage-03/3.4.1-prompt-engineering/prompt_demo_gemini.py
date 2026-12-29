# Gemini version (same idea as the old Anthropic handbook code). Key: GEMINI_API_KEY in .env.
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # genai_common.py kandupidikka

from genai_common import ask
from prompt_demo import build_prompt, parse_answer, TESTS  # prompt_demo.py-la irundhu

for ticket, expected in TESTS:
    text, _ = ask(build_prompt(ticket), max_tokens=500)
    print(ticket, "->", parse_answer(text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()), "| expected:", expected)
