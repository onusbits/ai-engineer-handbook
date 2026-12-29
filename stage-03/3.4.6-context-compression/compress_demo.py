# Saved from the old handbook lesson (kept here so nothing is lost).
KEEP_LAST = 4  # kadaisi 4 messages appadiye irukkum

def size(messages):
    # rough alavu: vaarthai kanakku (real app-la token count)
    return sum(len(m["text"].split()) for m in messages)

def extract_facts(messages):
    # demo-ku "key: value" varigala eduthukkudhu; real app-la chinna model
    facts = {}
    for m in messages:
        if m["role"] == "user" and ":" in m["text"]:
            key, value = m["text"].split(":", 1)
            facts[key.strip().lower()] = value.strip()  # pudhu value jeyikkum
    return facts

def compress(history):
    old, recent = history[:-KEEP_LAST], history[-KEEP_LAST:]
    facts = extract_facts(old)
    summary = "; ".join(f"{k}={v}" for k, v in facts.items())
    note = {"role": "user", "text": f"Earlier facts: {summary or 'none'}"}
    return [note] + recent

history = [
    {"role": "user", "text": "date: Friday"},
    {"role": "assistant", "text": "Noted. How many people will attend the meeting?"},
    {"role": "user", "text": "people: 5"},
    {"role": "assistant", "text": "Noted. Do you need a projector or a whiteboard?"},
    {"role": "user", "text": "people: 8"},
    {"role": "assistant", "text": "Updated to eight people. Any preferred time for it?"},
    {"role": "user", "text": "Morning is better"},
    {"role": "assistant", "text": "Green room is free at 10. Shall I book it?"},
    {"role": "user", "text": "Yes, go ahead"},
]

short = compress(history)
print(short[0]["text"])
print("Messages:", len(history), "->", len(short))
print("Words   :", size(history), "->", size(short))
