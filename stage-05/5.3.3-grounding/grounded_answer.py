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


def ask(prompt):
    return client.interactions.create(model=LLM, input=prompt).output_text.strip()


def grounded_answer(question):
    chunks = [c for c in retrieve(question) if c["score"] >= MIN_SCORE]
    if not chunks:
        return NO_ANSWER                # step 2: context illa-na LLM-a kooptaadhe

    context = "\n\n".join(f"[{c['section']}] {c['text']}" for c in chunks)
    # step 3: rules; context-kku veliya irundhu sollakoodaadhu
    answer = ask(f"""Answer using only the context. Do not use outside knowledge.
If the context does not contain the answer, reply exactly: {NO_ANSWER}

Context:
{context}

Question: {question}""")

    # step 4: judge; answer-la ovvoru vishayamum context-la irukka nu check
    verdict = ask(f"""Context:
{context}

Answer:
{answer}

Is every claim in the answer supported by the context? Reply only YES or NO.""")
    return answer if verdict.upper().startswith("YES") else NO_ANSWER


# onnu context-la irukkura question, onnu illaadha question
questions = [sys.argv[1]] if len(sys.argv) > 1 else [
    "What frontend skills does the candidate have?",
    "What is the candidate's favourite food?",
]
for question in questions:
    print(f"\nQ: {question}")
    print(f"A: {grounded_answer(question)}")
