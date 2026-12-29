import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, retrieve  # noqa: E402

TOP_K = 3
K_RRF = 60                             # RRF-oda normal value

question = sys.argv[1] if len(sys.argv) > 1 else "What is the candidate good at?"

# step 1: LLM question-a 3 vidhama maathi ezhudhum
reply = ask(f"""Write 3 different ways to ask this question for a search engine.
One per line, no numbering, no extra text.

Question: {question}""")
variants = [line.strip("-* ").strip() for line in reply.splitlines() if line.strip()][:3]
queries = [question] + variants
print("Queries:", queries)

# step 2: ovvoru query-kum search
chunk_of, rankings = {}, []
for query in queries:
    found = retrieve(query, k=5)
    rankings.append([c["id"] for c in found])
    chunk_of.update({c["id"]: c for c in found})

# step 3: RRF; pala list-lum mela vandha chunk mela pogum
scores = {}
for ranking in rankings:
    for rank, id_ in enumerate(ranking, start=1):
        scores[id_] = scores.get(id_, 0) + 1 / (K_RRF + rank)
top = sorted(scores, key=scores.get, reverse=True)[:TOP_K]
if not top:
    raise SystemExit("Match illa")

# step 4: answer
context = "\n\n".join(f"[{chunk_of[i]['section']}] {chunk_of[i]['text']}" for i in top)
print(ask(f"""Answer using only the context. If the answer is not there, say you do not know.

Context:
{context}

Question: {question}"""))
