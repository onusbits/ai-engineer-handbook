import json                            # embeddings.json padikka
import sys                             # command line-la question vaanga
from pathlib import Path

import chromadb                        # vector DB (uv add chromadb)
from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

HERE = Path(__file__).parent
SOURCE = HERE.parent / "5.2.1-embeddings" / "embeddings.json"
MODEL = "gemini-embedding-2"           # 5.2.1-la use pannina adhe model
SIZE = 768
TOP_K = 3                              # ethana chunks venum

load_dotenv()
client = genai.Client()

# step 1: DB folder-la save aagum; program nindrum data irukkum
db = chromadb.PersistentClient(path=str(HERE / "chroma_data"))
collection = db.get_or_create_collection(
    name="resume_chunks",
    configuration={"hnsw": {"space": "cosine"}},   # cosine-a distance-ku use pannu
)

if not SOURCE.exists():
    raise SystemExit(f"File illa: {SOURCE}. Mudhalla 5.2.1 run pannunga")
records = json.loads(SOURCE.read_text(encoding="utf-8"))
if any(r["embedding_model"] != MODEL for r in records):
    raise SystemExit("Model maarirukku; thirumba embed pannunga")

# step 2: upsert; thirumba run pannaalum duplicate aagaadhu
# embeddings kudukkurom; illa-na Chroma thannoda model-la embed pannidum
collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(records))],
    embeddings=[r["embedding"] for r in records],
    documents=[r["text"] for r in records],
    metadatas=[{"section": r["metadata"]["section"] or "none"} for r in records],
)
print(f"DB-la chunks: {collection.count()}")


def embed_query(question):
    # step 3: question-a same model-la vector aakkum (search query format)
    result = client.models.embed_content(
        model=MODEL,
        contents=[types.Content(parts=[types.Part(text=f"task: search result | query: {question}")])],
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    )
    return result.embeddings[0].values


question = sys.argv[1] if len(sys.argv) > 1 else "frontend developer"
section = sys.argv[2] if len(sys.argv) > 2 else None

# step 4: DB-a kelu; top-k-um filter-um DB-lae nadakkum
found = collection.query(
    query_embeddings=[embed_query(question)],
    n_results=TOP_K,
    where={"section": section} if section else None,
)

# step 5: print; cosine-la score = 1 - distance
print(f"Question: {question} | section filter: {section}")
for text, meta, distance in zip(found["documents"][0], found["metadatas"][0], found["distances"][0]):
    print(f"{1 - distance:.3f} | {meta['section']} | {text[:80]!r}")