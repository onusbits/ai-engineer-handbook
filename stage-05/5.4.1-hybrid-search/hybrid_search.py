import re                              # words-a pirikka
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import collection, retrieve  # noqa: E402

TOP_K = 3
K_RRF = 60                             # RRF-oda normal value

everything = collection.get()          # ellaa chunks (keyword search-ku)
text_of = dict(zip(everything["ids"], everything["documents"]))


def words(text):
    return set(re.findall(r"[a-z0-9+#.]+", text.lower()))


def keyword_rank(question):
    # step 1: exact words evlo match aagudhu nu ennu; adhigam mudhalla
    query = words(question)
    scored = [(len(query & words(text)), id_) for id_, text in text_of.items()]
    return [id_ for hits, id_ in sorted(scored, reverse=True) if hits > 0]


def vector_rank(question):
    # step 2: artham vechu ranking
    return [c["id"] for c in retrieve(question, k=10, min_score=0)]


def fuse(*rankings):
    # step 3: RRF; ovvoru list-lum mela irukkaradhuku adhiga point
    scores = {}
    for ranking in rankings:
        for rank, id_ in enumerate(ranking, start=1):
            scores[id_] = scores.get(id_, 0) + 1 / (K_RRF + rank)
    return sorted(scores, key=scores.get, reverse=True)


def show(title, ids):
    print(f"\n{title}")
    for id_ in ids[:TOP_K]:
        print(f"  {id_} | {text_of[id_][:60]!r}")


question = sys.argv[1] if len(sys.argv) > 1 else "FastAPI backend"
by_keyword, by_vector = keyword_rank(question), vector_rank(question)
show("Keyword mattum", by_keyword)
show("Vector mattum", by_vector)
show("Hybrid (RRF)", fuse(by_keyword, by_vector))
