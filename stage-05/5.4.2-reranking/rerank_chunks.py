import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, retrieve  # noqa: E402

TOP_K = 3

question = sys.argv[1] if len(sys.argv) > 1 else "What frontend skills does the candidate have?"

# step 1: vegama periya valai; 8 chunks eduthukko
candidates = retrieve(question, k=8, min_score=0)
if not candidates:
    raise SystemExit("Chunks illa")

# step 2: LLM ovvoru chunk-kum 0 to 10 score tharum
numbered = "\n".join(f"[{n}] {c['text'][:300]}" for n, c in enumerate(candidates, start=1))
reply = ask(f"""Score how well each chunk answers the question, from 0 (useless) to 10 (perfect).
Reply only with a JSON list of numbers, one number per chunk, in order.

Question: {question}

Chunks:
{numbered}""")

try:
    scores = json.loads(reply[reply.index("["): reply.rindex("]") + 1])
    if len(scores) != len(candidates):
        raise ValueError("score count maaridhu")
except ValueError:
    raise SystemExit(f"Judge reply puriyala: {reply}")

# step 3: pudhu score-padi sort; top K
reranked = sorted(zip(scores, candidates), key=lambda pair: pair[0], reverse=True)

print("Vector order:")
for c in candidates[:TOP_K]:
    print(f"  {c['score']:.3f} | {c['section']} | {c['text'][:60]!r}")
print("\nReranked:")
for score, c in reranked[:TOP_K]:
    print(f"  {score}/10 | {c['section']} | {c['text'][:60]!r}")
