"""FastAPI: POST /ask {question, section?} -> answer + sources."""
from functools import lru_cache

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from resume_rag import config
from resume_rag.answer import answer
from resume_rag.logs import log_query

app = FastAPI(title="Resume RAG Assistant")


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)
    section: str | None = None


@lru_cache
def deps():
    return config.get_client(), config.get_collection()


@app.post("/ask")
def ask(body: AskRequest):
    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question empty")
    client, collection = deps()
    try:
        result = answer(client, collection, question, section=body.section)
    except Exception as err:                         # API / DB error
        raise HTTPException(status_code=502, detail=f"Answer failed: {type(err).__name__}") from err
    log_query(question, result["chunks"], result["grounded"])
    return {"answer": result["answer"], "sources": result["sources"], "grounded": result["grounded"]}
