import sys
from pathlib import Path

from google.genai import types

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import LLM, client, db, embed  # noqa: E402

IMAGE = Path(__file__).resolve().parent.parent / "5.1.2-ocr" / "scan.png"   # 5.1.2-la use pannina image
question = sys.argv[1] if len(sys.argv) > 1 else "What text is in the scanned document?"

if not IMAGE.exists():
    raise SystemExit(f"Image illa: {IMAGE}")

# step 1: image-a LLM-ku kaattu; adhu text description tharum
caption = client.models.generate_content(
    model=LLM,
    contents=[
        types.Part.from_bytes(data=IMAGE.read_bytes(), mime_type="image/png"),
        "Describe this image in 2 sentences. Include any text you can read.",
    ],
).text.strip()
print("Caption:", caption)

# step 2: caption-a vector aakki, thani collection-la save (text chunks-oda kalakkaadhe)
images = db.get_or_create_collection("image_captions", configuration={"hnsw": {"space": "cosine"}})
images.upsert(
    ids=[IMAGE.name],
    embeddings=[embed(caption, kind="document")],
    documents=[caption],
    metadatas=[{"file": IMAGE.name}],
)

# step 3: question-a search; image file peyar-oda varum
found = images.query(query_embeddings=[embed(question)], n_results=1)
print(f"\nQuestion: {question}")
print(f"Match: {found['metadatas'][0][0]['file']} | score {1 - found['distances'][0][0]:.3f}")
print(f"Caption: {found['documents'][0][0][:100]!r}")
