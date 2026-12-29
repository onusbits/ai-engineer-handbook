"""Settings. Key illana udane niruththum."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
RESUME_PATH = ROOT / "data" / "resume.txt"
DB_PATH = ROOT / "chroma_data"
COLLECTION = "resume_chunks"

EMBED_MODEL = "gemini-embedding-2"   # lab-la use pannina adhe model
LLM = "gemini-3.8-flash"
SIZE = 768
TOP_K = 4
MIN_SCORE = 0.4                      # idhukku keezha irundha match illa
MAX_CHUNK_CHARS = 600
NO_ANSWER = "I do not know based on the resume."

load_dotenv()


def get_client():
    from google import genai

    if not os.getenv("GEMINI_API_KEY") and not os.getenv("GOOGLE_API_KEY"):
        raise SystemExit("API key illa. .env-la GEMINI_API_KEY vainga")
    return genai.Client()


def get_collection():
    import chromadb

    db = chromadb.PersistentClient(path=str(DB_PATH))
    return db.get_or_create_collection(
        name=COLLECTION,
        configuration={"hnsw": {"space": "cosine"}},   # score = 1 - distance
    )
