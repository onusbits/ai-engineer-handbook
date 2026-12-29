import sys                             # command line-la question vaanga
from pathlib import Path

import chromadb                        # 5.2.3-la install pannadhu
from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

HERE = Path(__file__).parent
DB_PATH = HERE.parent / "5.2.3-vector-db" / "chroma_data"
MODEL = "gemini-embedding-2"           # 5.2.1-la use pannina adhe model
SIZE = 768
TOP_K = 3

load_dotenv()
client = genai.Client()

if not DB_PATH.exists():
    raise SystemExit(f"DB illa: {DB_PATH}. Mudhalla 5.2.3 run pannunga")
collection = chromadb.PersistentClient(path=str(DB_PATH)).get_collection("resume_chunks")


def embed_query(question):
    # step 1: question-a same model-la vector aakkum
    result = client.models.embed_content(
        model=MODEL,
        contents=[types.Content(parts=[types.Part(text=f"task: search result | query: {question}")])],
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    )
    return result.embeddings[0].values


def search(question, where=None):
    # step 2: where kudutha DB adhukku porundha chunks-ulla mattum thedum
    found = collection.query(
        query_embeddings=[embed_query(question)],
        n_results=TOP_K,
        where=where,
    )
    if not found["ids"][0]:
        print("  Match illa")
    for text, meta, distance in zip(found["documents"][0], found["metadatas"][0], found["distances"][0]):
        print(f"  {1 - distance:.3f} | {meta['section']} | {text[:60]!r}")


question = sys.argv[1] if len(sys.argv) > 1 else "frontend developer"
# step 3: DB-la irukkura sections-a eduthukko
sections = sorted({m["section"] for m in collection.get(include=["metadatas"])["metadatas"]})
print("Sections:", sections)

# step 4: naalu vidhama search
print("\n1. Filter illa")
search(question)
print(f"\n2. Oru section: {sections[0]}")
search(question, {"section": sections[0]})
print(f"\n3. Rendu sections ($in): {sections[:2]}")
search(question, {"section": {"$in": sections[:2]}})
print("\n4. Illaadha section")
search(question, {"section": "nothing"})
