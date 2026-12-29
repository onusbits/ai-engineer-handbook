import json                            # embeddings.json padikka
import math                            # square root, distance
import sys                             # command line-la chunk number
from pathlib import Path

HERE = Path(__file__).parent
SOURCE = HERE.parent / "5.2.1-embeddings" / "embeddings.json"
TOP_K = 3
LAMBDA = 0.7                           # 1 = relevance mattum, 0 = diversity mattum

if not SOURCE.exists():
    raise SystemExit(f"File illa: {SOURCE}. Mudhalla 5.2.1 run pannunga")
records = json.loads(SOURCE.read_text(encoding="utf-8"))
vectors = [r["embedding"] for r in records]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cosine(a, b):
    # angle based; adhigam = pakkam
    return dot(a, b) / (math.hypot(*a) * math.hypot(*b))


def l2(a, b):
    # dhooram; kammi = pakkam
    return math.dist(a, b)


def show(title, ranked):
    print(f"\n{title}")
    for score, i in ranked:
        print(f"  {score:.3f} | chunk {i} | {records[i]['text'][:60]!r}")


def mmr(query, candidates):
    # step 4: relevance-um venum, already eduthadhoda ottaadhadhum venum
    picked = []
    while candidates and len(picked) < TOP_K:
        def value(i):
            repeat = max((cosine(vectors[i], vectors[j]) for j in picked), default=0)
            return LAMBDA * cosine(query, vectors[i]) - (1 - LAMBDA) * repeat

        best = max(candidates, key=value)
        picked.append(best)
        candidates.remove(best)
    return picked


# step 1: oru chunk-a query-a eduthukko; API vendaam, vectors already irukku
index = int(sys.argv[1]) if len(sys.argv) > 1 else 0
if not 0 <= index < len(records):
    raise SystemExit(f"Chunk number 0 to {len(records) - 1} kulla irukkanum")
query = vectors[index]
others = [i for i in range(len(vectors)) if i != index]
print(f"Query chunk {index}: {records[index]['text'][:80]!r}")

# step 2: moonu vidhama score; rendu rankings maaralaam
show("Cosine (adhigam = pakkam)",
     sorted(((cosine(query, vectors[i]), i) for i in others), reverse=True)[:TOP_K])
show("Dot product (adhigam = pakkam)",
     sorted(((dot(query, vectors[i]), i) for i in others), reverse=True)[:TOP_K])
show("L2 distance (kammi = pakkam)",
     sorted((l2(query, vectors[i]), i) for i in others)[:TOP_K])

# step 3: MMR; ore maadhiri chunks-a thavirkkum
picked = mmr(query, others[:])
show("MMR (relevance + diversity)", [(cosine(query, vectors[i]), i) for i in picked])
