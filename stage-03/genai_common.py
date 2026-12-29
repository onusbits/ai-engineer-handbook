# Shared helper for Stage 03 lessons.
# Gemini key is read from .env (GEMINI_API_KEY or GOOGLE_API_KEY). Model name comes from env.
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()  # lab root .env

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


_client = None


def client():
    """One shared client. A throwaway client gets garbage-collected mid-call
    and closes its HTTP connection ("client has been closed")."""
    global _client
    if _client is None:
        from google import genai
        _client = genai.Client()  # picks the key from env
    return _client


def ask(prompt, system=None, temperature=0.2, max_tokens=300):
    """One call, returns (text, usage). Used by most lessons."""
    from google.genai import types
    cfg = types.GenerateContentConfig(
        system_instruction=system,
        temperature=temperature,
        max_output_tokens=max_tokens,
    )
    r = client().models.generate_content(model=MODEL, contents=prompt, config=cfg)
    return r.text, r.usage_metadata


def need_arg(name):
    """Read a file path from the command line, or stop with a clear message."""
    if len(sys.argv) < 2:
        sys.exit(f"Usage: uv run <this file> <{name}>")
    p = Path(sys.argv[1])
    if not p.exists():
        sys.exit(f"File not found: {p}")
    return p


def chat(messages, system=None, temperature=0.2, max_tokens=300):
    """Multi-turn call. messages = [{"role": "user"|"assistant", "content": str}].
    Gemini calls the assistant role "model", so we convert it here."""
    from google.genai import types
    contents = [
        types.Content(role="model" if m["role"] == "assistant" else "user",
                      parts=[types.Part.from_text(text=m["content"])])
        for m in messages
    ]
    cfg = types.GenerateContentConfig(
        system_instruction=system, temperature=temperature, max_output_tokens=max_tokens)
    return client().models.generate_content(model=MODEL, contents=contents, config=cfg).text
