"""Stage 07 shared helper: Gemini client + ask() with key fallback.

Every stage07 lesson imports this, so the Gemini setup is written only once.
Hotel Assistant use case: guest booking requests flow through a LangGraph graph.

Key fallback: quota is per Google Cloud PROJECT, so extra keys must come from
different projects. Put them in .env as GEMINI_API_KEY, GEMINI_API_KEY_2, GEMINI_API_KEY_3 ...
When one key gets 429 (quota), ask() moves to the next key automatically.
"""
import os

from dotenv import load_dotenv         # .env-la irukka API keys load
from google import genai
from google.genai import errors, types

LLM = "gemini-3.8-flash"               # stage 04, 06-la use pannina adhe model
KEY_NAMES = ["GEMINI_API_KEY", "GOOGLE_API_KEY", "GEMINI_API_KEY_2", "GEMINI_API_KEY_3", "GEMINI_API_KEY_4"]

load_dotenv()
# Irukka keys-a order padi edu; same key rendu thadava irundha ondru mattum
KEYS = list(dict.fromkeys(os.environ[n] for n in KEY_NAMES if os.environ.get(n)))
if not KEYS:
    raise SystemExit("No Gemini key found. Add GEMINI_API_KEY (and optionally GEMINI_API_KEY_2, _3) to .env")

# attempts=1: 429 vandhaa silent-aa retry panni hang aagaama udane error kaattum
CLIENTS = [
    genai.Client(api_key=key, http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=1)))
    for key in KEYS
]
_current = 0                           # ippo use aagura key-oda index


def ask(prompt):
    # Simple prompt -> text answer (1 Gemini call). 429 vandhaa next key-ku maaru.
    global _current
    for _ in range(len(CLIENTS)):
        try:
            return CLIENTS[_current].interactions.create(model=LLM, input=prompt).output_text.strip()
        except errors.ClientError as exc:
            if exc.code != 429:        # quota illaadha vera error-a maraikkaadhu
                raise
            print(f"[key {_current + 1} of {len(CLIENTS)}] quota hit (429), switching key")
            _current = (_current + 1) % len(CLIENTS)
    raise RuntimeError("All keys hit the quota (429). Try again after the reset.")
