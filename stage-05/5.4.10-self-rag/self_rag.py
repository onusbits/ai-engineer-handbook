import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, retrieve  # noqa: E402

MAX_TRIES = 2
NO_ANSWER = "I do not know based on the resume."

question = sys.argv[1] if len(sys.argv) > 1 else "What frontend skills does the candidate have?"

# step 1: retrieval thevaiya nu LLM-a mudivu pannu
need = ask(f"""Does answering this question need information from the candidate's resume?
Reply only YES or NO.

Question: {question}""")
if not need.upper().startswith("YES"):
    print("Retrieval vendaam; direct answer:")
    raise SystemExit(ask(question))

chunks = retrieve(question, k=4)
if not chunks:
    raise SystemExit(NO_ANSWER)
context = "\n\n".join(f"[{c['section']}] {c['text']}" for c in chunks)

feedback = ""
for attempt in range(1, MAX_TRIES + 1):
    # step 2: answer ezhudhu (munnaadi feedback irundha adhaiyum kudu)
    answer = ask(f"""Answer using only the context. If the answer is not there, say: {NO_ANSWER}
{feedback}
Context:
{context}

Question: {question}""")

    # step 3: LLM thaan ezhudhina answer-a thaanae check pannum
    review = ask(f"""Context:
{context}

Answer:
{answer}

Is the answer fully supported by the context?
Reply with SUPPORTED or UNSUPPORTED, then one short reason.""")
    print(f"Try {attempt}: {review.splitlines()[0]}")
    if review.upper().startswith("SUPPORTED"):
        raise SystemExit(answer)
    feedback = f"A reviewer said: {review}\nFix the answer.\n"

print(NO_ANSWER)                       # step 4: rendu thadavaiyum fail aanaa safe answer
