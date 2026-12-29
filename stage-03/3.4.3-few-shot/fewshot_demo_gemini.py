# Gemini version (same idea as the old Anthropic handbook code). Key: GEMINI_API_KEY in .env.
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # genai_common.py kandupidikka

from genai_common import chat
from fewshot_demo import build_messages  # fewshot_demo.py-la irundhu

print(chat(build_messages("My refund for the room is missing"), max_tokens=100,
           system="Classify the message as booking, payment or other. Reply with the label only."))
