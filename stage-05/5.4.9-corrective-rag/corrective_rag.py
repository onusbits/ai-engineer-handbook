import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, retrieve  # noqa: E402

NO_ANSWER = "I do not know based on the resume."


def good_chunks(question):
    # step 1: retrieve; step 2: ovvoru chunk-kum LLM grade (YES / NO)
    keep = []
    for chunk in retrieve(question, k=4, min_score=0):
        verdict = ask(f"""Question: {question}

Chunk: {chunk['text'][:400]}

Does this chunk help answer the question? Reply only YES or NO.""")
        if verdict.upper().startswith("YES"):
            keep.append(chunk)
    return keep


question = sys.argv[1] if len(sys.argv) > 1 else "What does the candidate know about web apps?"
chunks = good_chunks(question)

if not chunks:
    # step 3: correct; query-a maathi, ore thadava thirumba try
    better = ask(f"Rewrite this as a better search query for a resume. Reply with the query only.\n\n{question}")
    print("Retry with:", better)
    chunks = good_chunks(better)

if not chunks:
    raise SystemExit(NO_ANSWER)

# step 4: nalla chunks-a vechu answer
context = "\n\n".join(f"[{c['section']}] {c['text']}" for c in chunks)
print(ask(f"""Answer using only the context. If the answer is not there, say: {NO_ANSWER}

Context:
{context}

Question: {question}"""))
