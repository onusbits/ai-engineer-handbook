"""Question embed -> Chroma search -> section filter + score threshold."""
from google.genai import types

from resume_rag import config


def embed_query(client, question):
    result = client.models.embed_content(
        model=config.EMBED_MODEL,
        contents=[types.Content(parts=[types.Part(text=f"task: search result | query: {question}")])],
        config=types.EmbedContentConfig(output_dimensionality=config.SIZE),
    )
    return result.embeddings[0].values


def retrieve(client, collection, question, k=config.TOP_K, section=None, min_score=config.MIN_SCORE):
    found = collection.query(
        query_embeddings=[embed_query(client, question)],
        n_results=k,
        where={"section": section} if section else None,
    )
    chunks = [
        {"id": id_, "text": text, "section": meta["section"], "score": 1 - distance}
        for id_, text, meta, distance in zip(
            found["ids"][0], found["documents"][0], found["metadatas"][0], found["distances"][0]
        )
    ]
    return [c for c in chunks if c["score"] >= min_score]
