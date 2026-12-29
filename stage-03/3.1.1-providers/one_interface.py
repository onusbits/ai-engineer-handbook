# Topic: 3.1.1 GPT, Gemini, Claude - hide the provider behind one small interface.
# Run: uv run stage-03/3.1.1-providers/one_interface.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import ask


class GeminiLLM:
    def generate(self, prompt):
        text, _ = ask(prompt)
        return text


class FakeLLM:
    """Same interface. Use it in tests, no key, no cost."""
    def generate(self, prompt):
        return "fake answer"


def summarize(llm, text):
    # App code depends on .generate() only, not on a provider.
    return llm.generate(f"Summarize in one line: {text}")


print(summarize(FakeLLM(), "Hotel check-in is at 2 PM."))
print(summarize(GeminiLLM(), "Hotel check-in is at 2 PM."))
# To add another provider, write one more class with generate(). Nothing else changes.
