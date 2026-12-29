import json                            # JSON padikka / ezhudha
import math                            # square root
from pathlib import Path               # file path velaigal

from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

HERE = Path(__file__).parent
SOURCE = HERE.parent / "5.1.4-metadata" / "chunks_with_metadata.json"
MODEL = "gemini-embedding-2"
SIZE = 768                             # ovvoru vector-la ethana numbers

load_dotenv()
client = genai.Client()


def embed(texts):
    # step 1: ovvoru text-um thani Content; illa-na ore vector dhaan varum
    result = client.models.embed_content(
        model=MODEL,
        contents=[types.Content(parts=[types.Part(text=t)]) for t in texts],
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    )
    return [e.values for e in result.embeddings]


def similarity(a, b):
    # step 2: cosine similarity; adhigam = artham pakkathula
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))


if not SOURCE.exists():
    raise SystemExit(f"File illa: {SOURCE}")

records = json.loads(SOURCE.read_text(encoding="utf-8"))
# step 3: gemini-embedding-2 document format: title + text
docs = [f"title: {r['metadata']['section'] or 'none'} | text: {r['text']}"
        for r in records]
for record, vector in zip(records, embed(docs), strict=True):
    record["embedding"] = vector
    record["embedding_model"] = MODEL

# step 4: indent illaama save (illa-na aayirakanakkula lines varum)
(HERE / "embeddings.json").write_text(json.dumps(records), encoding="utf-8")
print(f"Chunks: {len(records)} | numbers per chunk: {len(records[0]['embedding'])}")
print("First 5:", [round(n, 3) for n in records[0]["embedding"][:5]])

# step 5: artham puriyudha nu oru chinna test
query, near, far = embed([
    "frontend developer", "React and JavaScript", "chicken biryani recipe",
])
print("frontend vs React  :", round(similarity(query, near), 3))
print("frontend vs biryani:", round(similarity(query, far), 3))