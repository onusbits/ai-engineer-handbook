# Saved from the old handbook lesson (kept here so nothing is lost).
import re

STOP = {"the", "a", "is", "i", "my", "can", "for", "of", "to", "how", "are"}

# 1. company documents (real app-la database / vector DB-la irukkum)
DOCS = [
    {"id": "cancel", "team": "all", "text": "You can cancel a booking one hour before it starts"},
    {"id": "limit", "team": "all", "text": "Maximum booking time is two hours"},
    {"id": "food", "team": "all", "text": "Food is not allowed in meeting rooms"},
    {"id": "hr", "team": "hr", "text": "HR can cancel any booking for interviews"},
]

def words(text):
    # mukkiyam illaadha vaarthaigala neekkudhu
    return set(re.findall(r"[a-z]+", text.lower())) - STOP

def select(question, team, top_k=2, budget=20):
    # step 1: permission filter (indha user paakkalaamaa?)
    allowed = [d for d in DOCS if d["team"] in ("all", team)]
    # step 2: score = kelvi-yum document-um othu pora vaarthaigal
    scored = [(len(words(question) & words(d["text"])), d) for d in allowed]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    # step 3: score 0 vendaam, top_k mattum, word budget thaandakkoodaadhu
    chosen, used = [], 0
    for score, d in scored:
        length = len(d["text"].split())
        if score > 0 and len(chosen) < top_k and used + length <= budget:
            chosen.append((d["id"], score))
            used += length
    return chosen

print(select("Can I cancel my booking?", team="sales"))
print(select("Can I cancel my booking?", team="hr"))
print(select("Is parking free?", team="sales"))
