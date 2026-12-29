import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, retrieve  # noqa: E402

TOP_K = 3

question = sys.argv[1] if len(sys.argv) > 1 else "web developer experience"

# step 1: LLM-a related words, synonyms kekkurom
reply = ask(f"""List 4 short search terms or synonyms related to this question.
One per line, no numbering, no extra text.

Question: {question}""")
terms = [line.strip("-* ").strip() for line in reply.splitlines() if line.strip()][:4]
print("Expanded terms:", terms)

# step 2: question + ovvoru term-kum search; ovvoru chunk-kum best score vechukko
best = {}
for query in [question] + terms:
    for chunk in retrieve(query, k=3):
        if chunk["id"] not in best or chunk["score"] > best[chunk["id"]]["score"]:
            best[chunk["id"]] = chunk

print("\nBefore (question mattum):")
for c in retrieve(question, k=TOP_K):
    print(f"  {c['score']:.3f} | {c['section']} | {c['text'][:60]!r}")

print("\nAfter (expanded):")
for c in sorted(best.values(), key=lambda c: c["score"], reverse=True)[:TOP_K]:
    print(f"  {c['score']:.3f} | {c['section']} | {c['text'][:60]!r}")
