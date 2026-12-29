import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import ask  # noqa: E402

MAX_TURNS = 4                          # last 4 guest+assistant turns mattum prompt-la poagum (window)
QUESTIONS = [
    "Hi, my name is Ravi and I want a deluxe room.",
    "What is my name?",
    "Which room type did I ask for?",
]

history = []                           # short-term memory: indha chat-oda messages mattum

for question in QUESTIONS:
    # step 1: window-kulla irukka pazhaiya messages-a transcript-aa maathu
    recent = history[-MAX_TURNS * 2:]
    transcript = "\n".join(f"{who}: {text}" for who, text in recent) or "(empty)"

    # step 2: transcript + pudhu question model-ku anuppu
    prompt = (
        "You are a hotel assistant. Answer in one short sentence.\n"
        f"Conversation so far:\n{transcript}\n"
        f"Guest: {question}\nAssistant:"
    )
    answer = ask(prompt)
    print(f"Guest: {question}\nAssistant: {answer}\n")

    # step 3: indha turn-a history-la serthu vai
    history += [("Guest", question), ("Assistant", answer)]
