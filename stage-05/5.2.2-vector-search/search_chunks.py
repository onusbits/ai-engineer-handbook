import json                            # embeddings.json padikka
import math                            # square root
import sys                             # command line-la question vaanga
from pathlib import Path

from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

HERE = Path(__file__).parent
SOURCE = HERE.parent / "5.2.1-embeddings" / "embeddings.json"
MODEL = "gemini-embedding-2"           # 5.2.1-la use pannina adhe model
SIZE = 768
TOP_K = 3                              # ethana chunks venum
MIN_SCORE = 0.4                        # idhukku keezha irundhaa match illa (unga scores paathu maathunga)

load_dotenv()
client = genai.Client()


def embed_query(question):
    # step 1: question-a same model-la vector aakkum (search query format)
    result = client.models.embed_content(
        model=MODEL,
        contents=[types.Content(parts=[types.Part(text=f"task: search result | query: {question}")])],
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    )
    return result.embeddings[0].values


def similarity(a, b):
    # step 2: cosine similarity; adhigam = pakkam
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))


def search(question, records, section=None):
    query_vector = embed_query(question)
    scored = []
    for record in records:
        # step 3: metadata filter; section kudutha adhu mattum paarkkum
        if section and record["metadata"]["section"] != section:
            continue
        scored.append((similarity(query_vector, record["embedding"]), record))
    # step 4: score adhigam mudhalla; top K edu; threshold-ku keezha irundha thookidum
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [(s, r) for s, r in scored[:TOP_K] if s >= MIN_SCORE]


if not SOURCE.exists():
    raise SystemExit(f"File illa: {SOURCE}. Mudhalla 5.2.1 run pannunga")

records = json.loads(SOURCE.read_text(encoding="utf-8"))
if any(r["embedding_model"] != MODEL for r in records):
    raise SystemExit("Model maarirukku; thirumba embed pannunga")

question = sys.argv[1] if len(sys.argv) > 1 else "frontend developer"
section = sys.argv[2] if len(sys.argv) > 2 else None

# step 5: results print
results = search(question, records, section)
print(f"Question: {question} | section filter: {section}")
if not results:
    print("Match illa")
for score, record in results:
    print(f"{score:.3f} | {record['metadata']['section']} | {record['text'][:80]!r}")