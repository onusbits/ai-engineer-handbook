import hashlib               # chunk text-oda fingerprint
import json                  # JSON padikka / ezhudha
import re                    # page marker, heading thedha
from pathlib import Path     # file path velaigal

HERE = Path(__file__).parent
SOURCE = HERE.parent / "5.1.3-chunking" / "chunks.json"  # chunking output
PAGE = re.compile(r"\[page (\d+)\]", re.IGNORECASE)
HEADING = re.compile(r"^#{1,6} +(.+)$", re.MULTILINE)

# step 1: document muzhukkum podhuvaana details
DOC = {"doc_id": "resume", "source": "sample.pdf",
       "owner_id": "user_001", "doc_type": "resume"}


def enrich(chunks):
    page, section, records = 1, "General", []
    for item in chunks:
        text = item["text"]
        # step 2: chunk endha page, endha section-la start aagudhu
        first_page = PAGE.match(text)
        start_page = int(first_page[1]) if first_page else page
        first_head = HEADING.match(PAGE.sub("", text).lstrip())
        pages = [int(n) for n in PAGE.findall(text)]
        heads = HEADING.findall(text)
        records.append({
            "chunk_id": f"{DOC['doc_id']}-{item['id']}",
            "text": text,
            "metadata": {
                **DOC,
                "pages": sorted({start_page, *pages}),
                "section": first_head[1] if first_head else section,
                # step 3: text maariducha nu kandupidikka
                "hash": hashlib.sha256(text.encode("utf-8")).hexdigest()[:12],
            },
        })
        # step 4: adutha chunk-ku page, section-a nyabagam vechukko
        page = pages[-1] if pages else page
        section = heads[-1] if heads else section
    return records


if not SOURCE.exists():
    raise SystemExit(f"File illa: {SOURCE}")

records = enrich(json.loads(SOURCE.read_text(encoding="utf-8")))
# step 5: pudhu file-la save pannu
(HERE / "chunks_with_metadata.json").write_text(
    json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8"
)
for r in records:
    m = r["metadata"]
    print(r["chunk_id"], m["pages"], m["section"])