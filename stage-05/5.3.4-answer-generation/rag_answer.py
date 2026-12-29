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
NO_ANSWER = "I do not know based on the resume."

load_dotenv()
client = genai.Client()

if not DB_PATH.exists():
    raise SystemExit(f"DB illa: {DB_PATH}. Mudhalla 5.2.3 run pannunga")
collection = chromadb.PersistentClient(path=str(DB_PATH)).get_collection("resume_chunks")


def retrieve(question):
    # step 1: question embed -> Chroma-la top-k chunks -> threshold
    vector = client.models.embed_content(
        model=EMBED_MODEL,
        contents=[types.Content(parts=[types.Part(text=f"task: search result | query: {question}")])],
        config=types.EmbedContentConfig(output_dimensionality=SIZE),
    ).embeddings[0].values
    found = collection.query(query_embeddings=[vector], n_results=TOP_K)
    chunks = [
        {"text": text, "section": meta["section"], "score": 1 - distance}
        for text, meta, distance in zip(found["documents"][0], found["metadatas"][0], found["distances"][0])
    ]
    return [c for c in chunks if c["score"] >= MIN_SCORE]


def make_prompt(question, chunks):
    # step 2: numbered context + rules (grounding + citations)
    context = "\n\n".join(f"[{n}] ({c['section']}) {c['text']}" for n, c in enumerate(chunks, start=1))
    return f"""You answer questions about a resume.
Use only the context. Add the source number after each fact, like [1].
If the context does not contain the answer, reply exactly: {NO_ANSWER}
Keep the answer short.

Context:
{context}

Question: {question}"""


def answer(question):
    chunks = retrieve(question)
    if not chunks:
        return NO_ANSWER, []           # context illa-na LLM call illa
    try:
        # step 3: generate
        text = client.interactions.create(model=LLM, input=make_prompt(question, chunks)).output_text
    except Exception as error:         # API error vandha app udaiyaama sollu
        return f"Sorry, the answer service failed: {error}", []
    # step 4: answer-la vandha numbers-a sources aakku
    numbers = sorted({int(n) for n in re.findall(r"\[(\d+)\]", text)})
    return text, [chunks[n - 1] for n in numbers if 1 <= n <= len(chunks)]


question = sys.argv[1] if len(sys.argv) > 1 else "What frontend skills does the candidate have?"
text, sources = answer(question)
print(text)
for chunk in sources:
    print(f"  source: {chunk['section']} | {chunk['text'][:60]!r}")
