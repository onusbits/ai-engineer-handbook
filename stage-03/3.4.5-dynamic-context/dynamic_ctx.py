# Topic: 3.4.5 Dynamic context - build context per request, not once.
# Run: uv run stage-03/3.4.5-dynamic-context/dynamic_ctx.py
# Offline: shows how the same question gets different context for different users.
from datetime import date

POLICIES = {"gold": "Gold members get free late checkout.", "std": "Standard checkout is 11 AM."}
USERS = {"u1": {"name": "Asha", "tier": "gold"}, "u2": {"name": "Ravi", "tier": "std"}}


def build_context(user_id, question):
    user = USERS[user_id]
    parts = [f"Today: {date.today().isoformat()}", f"Guest: {user['name']}",
             f"Policy: {POLICIES[user['tier']]}"]
    if "checkout" in question.lower():     # add a part only when it is needed
        parts.append("Note: late checkout needs front-desk approval.")
    return "\n".join(parts) + f"\nQuestion: {question}"


for uid in ("u1", "u2"):
    print(build_context(uid, "Can I get late checkout?"), "\n")
