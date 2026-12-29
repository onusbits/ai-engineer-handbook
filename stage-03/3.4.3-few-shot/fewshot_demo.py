# Saved from the old handbook lesson (kept here so nothing is lost).
import re

# 1. example bank: (user message, sariyaana label)
EXAMPLES = [
    ("I was charged twice for my room", "payment"),
    ("Book a room for 5 people on Friday", "booking"),
    ("Do you have parking?", "other"),
    ("Refund not received after cancelling", "payment"),
    ("Change my booking to Monday", "booking"),
    ("The app icon looks nice", "other"),
]

def words(text):
    # text-a chinna ezhuthu vaarthaigala pirikkudhu
    return set(re.findall(r"[a-z]+", text.lower()))

def pick_examples(message, per_label=1):
    # ovvoru label-layum, message-oda adhiga vaarthai othu pora example
    picked = []
    for label in ("booking", "payment", "other"):
        same = [e for e in EXAMPLES if e[1] == label]
        same.sort(key=lambda e: len(words(e[0]) & words(message)), reverse=True)
        picked += same[:per_label]
    return picked

def build_messages(message):
    # examples-a pazhaya user / assistant pechu maari anupparom
    messages = []
    for text, label in pick_examples(message):
        messages.append({"role": "user", "content": text})
        messages.append({"role": "assistant", "content": label})
    messages.append({"role": "user", "content": message})
    return messages

for m in build_messages("My refund for the room is missing"):
    print(f"{m['role']:9} | {m['content']}")
