import re                              # [1] maadhiri citations-a kandupidikka
import sys                             # command line-la question vaanga
from pathlib import Path

import chromadb                        # 5.2.3-la install pannadhu
from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

HERE = Path(__file__).parent
DB_PATH = HERE.parent / "5.2.3-vector-db" / "chroma_data"
EMBED_MODEL = "gemini-embedding-2"     # 5.2.1-la use pannina adhe model
LLM = "gemini-3.8-flash"               # stage 04-la use pannina adhe model
SIZE = 768
TOP_K = 4
MIN_SCORE = 0.4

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


question = sys.argv[1] if len(sys.argv) > 1 else "What frontend skills does the candidate have?"
chunks = [c for c in retrieve(question) if c["score"] >= MIN_SCORE]
if not chunks:
    raise SystemExit("Match illa; LLM-ku anuppa vendaam")

# step 2: ovvoru chunk-kum number kudu; LLM adhai dhaan cite pannum
context = "\n\n".join(f"[{n}] ({c['section']}) {c['text']}" for n, c in enumerate(chunks, start=1))
prompt = f"""Answer the question using only the context below.
After each fact, add the source number in square brackets, like [1].
If the answer is not in the context, say you do not know.

Context:
{context}

Question: {question}"""
answer = client.interactions.create(model=LLM, input=prompt).output_text
print(answer)

# step 3: answer-la vandha numbers-a eduthu, sources-a kaattu
cited = sorted({int(n) for n in re.findall(r"\[(\d+)\]", answer)})
print("\nSources:")
for n in cited:
    if 1 <= n <= len(chunks):
        chunk = chunks[n - 1]
        print(f"[{n}] {chunk['section']} | {chunk['text'][:60]!r}")
    else:
        print(f"[{n}] invalid citation (model thappa number sonnadhu)")
