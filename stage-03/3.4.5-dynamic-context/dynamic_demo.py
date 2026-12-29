# Saved from the old handbook lesson (kept here so nothing is lost).
# 1. sample data (real app-la database / API-la irundhu varum)
BOOKINGS = {"u1": ["Blue room, Mon 10:00"], "u2": ["Green room, Tue 15:00"]}
FREE_ROOMS = ["Blue (4 seats)", "Green (8 seats)"]
POLICY = "Max booking is 2 hours."

def detect_needs(question):
    # demo-ku keyword check; real app-la classifier / tool calling
    text = question.lower()
    needs = []
    if "my booking" in text:
        needs.append("my_bookings")
    if "free" in text or "available" in text:
        needs.append("free_rooms")
    if "how long" in text or "hours" in text:
        needs.append("policy")
    return needs

def build_context(user_id, question):
    # kelvi-ku thevaiyaanadhai mattum, indha request-ku pudhusa edukkudhu
    sources = {
        # user_id login-la irundhu varudhu, user message-la irundhu illa
        "my_bookings": lambda: BOOKINGS.get(user_id, []),
        "free_rooms": lambda: FREE_ROOMS,
        "policy": lambda: [POLICY],
    }
    parts = []
    for name in detect_needs(question):
        rows = sources[name]() or ["none"]
        parts.append(f"<{name}>\n" + "\n".join(rows) + f"\n</{name}>")
    return "\n".join(parts) or "<no_extra_context/>"

for q in ["Show my booking", "Which room is free?", "Hello"]:
    print(f"--- {q}")
    print(build_context("u1", q))
