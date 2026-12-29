"""Stage 05 shared helpers: Gemini client, Chroma collection, embed(), retrieve(), ask().

5.4 lessons-la ovvoru file-lum thirumba ezhudhaama, idhai import pannum.
"""
from pathlib import Path

import chromadb                        # 5.2.3-la install pannadhu
from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

HERE = Path(__file__).parent
DB_PATH = HERE / "08_vector_db" / "chroma_data"
EMBED_MODEL = "gemini-embedding-2"     # 5.2.1-la use pannina adhe model
LLM = "gemini-3.8-flash"               # stage 04-la use pannina adhe model
SIZE = 768
MIN_SCORE = 0.4                        # idhukku keezha irundha match illa

load_dotenv()
client = genai.Client()

if not DB_PATH.exists():
    raise SystemExit(f"DB illa: {DB_PATH}. Mudhalla 5.2.3 run pannunga")
db = chromadb.PersistentClient(path=str(DB_PATH))
collection = db.get_collection("resume_chunks")


def embed(text, kind="query"):
    # query, document-ku format vera vera
    prefix = "task: search result | query: " if kind == "query" else "title: none | text: "
    result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=[types.Content(parts=[types.Part(text=prefix + text)])],
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    )
    return result.embeddings[0].values


def retrieve(question, k=4, where=None, min_score=MIN_SCORE):
    # question embed -> Chroma-la top-k -> threshold
    found = collection.query(query_embeddings=[embed(question)], n_results=k, where=where)
    chunks = [
        {"id": id_, "text": text, "section": meta["section"], "score": 1 - distance}
        for id_, text, meta, distance in zip(
            found["ids"][0], found["documents"][0], found["metadatas"][0], found["distances"][0]
        )
    ]
    return [c for c in chunks if c["score"] >= min_score]


def ask(prompt):
    # oru prompt anuppi text answer vaangum
    return client.interactions.create(model=LLM, input=prompt).output_text.strip()
