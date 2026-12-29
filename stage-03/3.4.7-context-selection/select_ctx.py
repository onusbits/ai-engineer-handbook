# Topic: 3.4.7 Context selection - send only the few chunks that matter.
# Run: uv run stage-03/3.4.7-context-selection/select_ctx.py
# Offline, simple word-overlap scoring. Real systems use embeddings (Stage 05).
CHUNKS = [
    "Check-in starts at 2 PM and ends at midnight.",
    "Breakfast is served from 7 AM to 10 AM.",
    "Late checkout is free for Gold members.",
    "The pool is closed on Mondays for cleaning.",
    "Checkout time is 11 AM for all guests.",
]


def score(question, chunk):
    q = set(question.lower().replace("?", "").split())
    return len(q & set(chunk.lower().replace(".", "").split()))


def select(question, k=2, min_score=1):
    ranked = sorted(CHUNKS, key=lambda c: score(question, c), reverse=True)
    return [c for c in ranked[:k] if score(question, c) >= min_score]


for q in ["What time is checkout?", "Is late checkout free?"]:
    print(q)
    for c in select(q):
        print("  -", c)
