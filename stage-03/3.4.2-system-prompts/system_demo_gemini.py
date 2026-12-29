# Gemini version (same idea as the old Anthropic handbook code). Key: GEMINI_API_KEY in .env.
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # genai_common.py kandupidikka

from genai_common import chat
from system_demo import build_request  # system_demo.py-la irundhu

request = build_request([], "Can you write my resignation letter?")  # scope-ku veliya
print(chat(request["messages"], system=request["system"]))
