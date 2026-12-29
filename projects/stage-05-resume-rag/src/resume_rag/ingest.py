"""Resume parse -> section-wise chunks -> embeddings -> Chroma (upsert)."""
import re

from google.genai import types

from resume_rag import config

SECTIONS = {"summary", "skills", "experience", "projects", "education", "certifications"}
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?\d[\s-]?){10,13}(?!\d)")


def find_private_data(text):
    # phone / email irundha list-a tharum
    found = []
    if EMAIL_RE.search(text):
        found.append("email")
    if PHONE_RE.search(text):
        found.append("phone")
    return found


def split_sections(text):
    # heading thani line-la irundha adhu pudhu section
    sections, current, lines = [], "none", []
    for line in text.splitlines():
        name = line.strip().rstrip(":").lower()
        if name in SECTIONS:
            if lines:
                sections.append((current, "\n".join(lines)))
            current, lines = name, []
        elif line.strip():
            lines.append(line.strip())
    if lines:
        sections.append((current, "\n".join(lines)))
    return sections


def chunk_text(body, max_chars=config.MAX_CHUNK_CHARS):
    # line-a serthu, max_chars thaandina pudhu chunk
    chunks, current = [], ""
    for line in body.splitlines():
        if current and len(current) + len(line) + 1 > max_chars:
            chunks.append(current)
            current = ""
        current = f"{current}\n{line}".strip()
    if current:
        chunks.append(current)
    return chunks


def build_chunks(text):
    result = []
    for section, body in split_sections(text):
        for i, piece in enumerate(chunk_text(body)):
            result.append({"id": f"{section}_{i}", "text": piece, "section": section})
    return result


def embed_documents(client, texts):
    vectors = []
    for text in texts:
        result = client.models.embed_content(
            model=config.EMBED_MODEL,
            contents=[types.Content(parts=[types.Part(text=f"title: none | text: {text}")])],
            config=types.EmbedContentConfig(output_dimensionality=config.SIZE),
        )
        vectors.append(result.embeddings[0].values)
    return vectors


def main():
    if not config.RESUME_PATH.exists():
        raise SystemExit(f"File illa: {config.RESUME_PATH}")
    text = config.RESUME_PATH.read_text(encoding="utf-8")
    private = find_private_data(text)
    if private:
        raise SystemExit(f"Resume-la {', '.join(private)} irukku. Nikkittu thirumba run pannunga")

    chunks = build_chunks(text)
    if not chunks:
        raise SystemExit("Chunks illa; resume.txt-a check pannunga")

    client = config.get_client()
    collection = config.get_collection()
    collection.upsert(                      # thirumba run pannaalum duplicate aagaadhu
        ids=[c["id"] for c in chunks],
        embeddings=embed_documents(client, [c["text"] for c in chunks]),
        documents=[c["text"] for c in chunks],
        metadatas=[{"section": c["section"]} for c in chunks],
    )
    print(f"Chunks stored: {collection.count()}")


if __name__ == "__main__":
    main()
