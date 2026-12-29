import json                  # chunks-a file-la save panna
from pathlib import Path     # file path velaigal

HERE = Path(__file__).parent
SOURCE = HERE.parent / "5.1.1-parsing" / "sample.md"  # parsing output
MAX_CHARS = 800              # oru chunk-oda max size
OVERLAP = 200                # repeat aagura max size


def split_pieces(text):
    # step 1: blank line vechu paragraphs-a pirikkum
    for para in text.split("\n\n"):
        para = para.strip()
        if not para:
            continue
        if len(para) <= MAX_CHARS:
            yield para
            continue
        # step 2: romba periya paragraph-a overlap-oda vettum
        for start in range(0, len(para) - OVERLAP, MAX_CHARS - OVERLAP):
            yield para[start:start + MAX_CHARS]


def chunk(text):
    chunks, current = [], []
    for piece in split_pieces(text):
        # step 3: size thaandinaa pazhaya chunk-a close pannu
        if current and len("\n\n".join(current + [piece])) > MAX_CHARS:
            chunks.append("\n\n".join(current))
            last = current[-1]
            # step 4: kadaisi chinna paragraph-a thirumba serkkum (overlap)
            fits = len(last) <= OVERLAP and len(last) + len(piece) + 2 <= MAX_CHARS
            current = [last] if fits else []
        current.append(piece)
    if current:
        chunks.append("\n\n".join(current))
    return chunks


if not SOURCE.exists():
    raise SystemExit(f"File illa: {SOURCE}")

result = chunk(SOURCE.read_text(encoding="utf-8"))
records = [{"id": i, "text": c} for i, c in enumerate(result, start=1)]
# step 5: chunks.json-la save pannu
(HERE / "chunks.json").write_text(
    json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8"
)
for r in records:
    print(r["id"], len(r["text"]), r["text"][:60].replace("\n", " "))