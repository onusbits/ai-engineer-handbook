import sys                             # command line-la question vaanga
from pathlib import Path

import chromadb                        # 5.2.3-la install pannadhu
from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

HERE = Path(__file__).parent
DB_PATH = HERE.parent / "5.2.3-vector-db" / "chroma_data"
EMBED_MODEL = "gemini-embedding-2"     # 5.2.1-la use pannina adhe model
SIZE = 768
TOP_K = 5
MIN_SCORE = 0.4                        # idhukku keezha irundha context-la serkkaadhe
MAX_CHARS = 1500                       # context-oda mela ellai

load_dotenv()
client = genai.Client()

if not DB_PATH.exists():
    raise SystemExit(f"DB illa: {DB_PATH}. Mudhalla 5.2.3 run pannunga")
collection = chromadb.PersistentClient(path=str(DB_PATH)).get_collection("resume_chunks")


def retrieve(question):
    # step 1: question embed -> Chroma-la top-k chunks
    vector = client.models.embed_content(
        model=EMBED_MODEL,
        contents=[types.Content(parts=[types.Part(text=f"task: search result | query: {question}")])],
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    ).embeddings[0].values
    found = collection.query(query_embeddings=[vector], n_results=TOP_K)
    return [
        {"text": text, "section": meta["section"], "score": 1 - distance}
        for text, meta, distance in zip(found["documents"][0], found["metadatas"][0], found["distances"][0])
    ]


def build_context(chunks):
    # step 2: kammi score thookku, limit-ku mela pogaadhe
    parts, used = [], 0
    for chunk in chunks:               # score adhigam mudhalla dhaan varum
        if chunk["score"] < MIN_SCORE:
            continue
        if used + len(chunk["text"]) > MAX_CHARS:
            break
        parts.append(f"[{chunk['section']}] {chunk['text']}")
        used += len(chunk["text"])
    return "\n\n".join(parts)


question = sys.argv[1] if len(sys.argv) > 1 else "What frontend skills does the candidate have?"
context = build_context(retrieve(question))
if not context:
    raise SystemExit("Match illa; LLM-ku anuppa vendaam")

# step 3: rules + context + question; idhu dhaan LLM-ku pogum prompt
prompt = f"""Answer the question using only the context below.
If the answer is not in the context, say you do not know.

Context:
{context}

Question: {question}"""
print(prompt)                          # inga LLM call illa; prompt-a mattum paarkkirom
