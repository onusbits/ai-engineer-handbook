"""Context build -> LLM answer with [n] citations -> validate -> sources."""
import re

from resume_rag import config
from resume_rag.retrieve import retrieve

PROMPT = """You answer questions about a candidate using ONLY the numbered context.
Cite the chunks you used like [1] or [2]. If the context does not contain the answer,
reply exactly: {no_answer}

Context:
{context}

Question: {question}
Answer:"""


def build_context(chunks):
    return "\n\n".join(f"[{i}] ({c['section']}) {c['text']}" for i, c in enumerate(chunks, start=1))


def parse_citations(text, chunk_count):
    # model ezhudhina [n]-a code-lae check; illaadha number-a veliya thallum
    numbers = sorted({int(n) for n in re.findall(r"\[(\d+)\]", text)})
    valid = [n for n in numbers if 1 <= n <= chunk_count]
    invalid = [n for n in numbers if n not in valid]
    return valid, invalid


def ask_llm(client, prompt):
    return client.interactions.create(model=config.LLM, input=prompt).output_text.strip()


def answer(client, collection, question, section=None):
    chunks = retrieve(client, collection, question, section=section)
    if not chunks:                                   # weak chunks -> LLM-a kekkaadhu
        return {"answer": config.NO_ANSWER, "sources": [], "grounded": False, "chunks": []}

    prompt = PROMPT.format(no_answer=config.NO_ANSWER, context=build_context(chunks), question=question)
    text = ask_llm(client, prompt)
    valid, invalid = parse_citations(text, len(chunks))
    if text == config.NO_ANSWER or not valid:        # citation illa -> grounded-nu nambaadhu
        return {"answer": config.NO_ANSWER, "sources": [], "grounded": False, "chunks": chunks}

    sources = [{"n": n, "id": chunks[n - 1]["id"], "section": chunks[n - 1]["section"],
                "score": round(chunks[n - 1]["score"], 3)} for n in valid]
    return {"answer": text, "sources": sources, "grounded": True, "invalid_citations": invalid, "chunks": chunks}
