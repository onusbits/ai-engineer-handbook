"""Semantic memory: hotel facts, meaning-vechu search (keyword match illa). Embeddings stage 05 maadhiri."""
import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import embed  # noqa: E402

MIN_SCORE = 0.35                       # idhukku keezha irundha fact match illa (score print aagum; thevaina maathunga)
FACTS = [
    "Pets are not allowed in rooms, but guide dogs are welcome.",
    "Check-out time is 11:00 AM and late check-out costs half a night.",
    "Breakfast is served from 7 to 10 AM in the Garden Cafe.",
    "The rooftop pool is open from 6 AM to 9 PM.",
    "Free parking is available for all hotel guests.",
    "An airport shuttle is available for 800 INR one way if booked 24 hours before.",
]
_vectors = []                          # facts-oda embeddings; mudhal use-la mattum calculate aagum


def _cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))


def lookup_fact(question):
    # step 1: facts-a oru thadava embed pannu (cache)
    if not _vectors:
        _vectors.extend(embed(FACTS, kind="document"))
    # step 2: question-a embed pannu, ovvoru fact-oda cosine score paaru
    query = embed([question], kind="query")[0]
    scored = sorted(((_cosine(query, v), f) for v, f in zip(_vectors, FACTS)), reverse=True)
    top = [{"fact": f, "score": round(s, 3)} for s, f in scored[:2] if s >= MIN_SCORE]
    return {"facts": top} if top else {"facts": [], "note": "no related fact"}


DECLARATIONS = [{
    "type": "function",
    "name": "lookup_fact",
    "description": "Find hotel facts related in meaning to a guest question, such as rules, timings and services.",
    "parameters": {
        "type": "object",
        "properties": {"question": {"type": "string", "description": "The guest question in plain words"}},
        "required": ["question"],
    },
}]

FUNCTIONS = {"lookup_fact": lookup_fact}
