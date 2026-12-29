import json                            # JSON padikka / ezhudha
import re                              # text-a words-a pirikka
import sys                             # command-la query vaanga
from collections import Counter, defaultdict
from pathlib import Path               # file path velaigal

HERE = Path(__file__).parent
SOURCE = HERE.parent / "5.1.4-metadata" / "chunks_with_metadata.json"
SKIP = {"a", "an", "and", "the", "of", "in", "on", "to", "for", "with", "is"}


def tokenize(text):
    # step 1: chinna ezhuthu words; C++, C#, Node.js odaiyaadhu
    words = re.findall(r"[a-z0-9+#.]+", text.lower())
    return {w.strip(".") for w in words} - SKIP - {""}


def build_index(records):
    # step 2: word -> andha word irukkura chunk ids
    index = defaultdict(list)
    for r in records:
        for word in sorted(tokenize(r["text"])):
            index[word].append(r["chunk_id"])
    return index


def search(query, index, records, owner_id, top_k=3):
    # step 3: indha owner-oda chunks mattum (metadata filter)
    allowed = {r["chunk_id"] for r in records
               if r["metadata"]["owner_id"] == owner_id}
    # step 4: ethana query words match aagudho adhu score
    scores = Counter()
    for word in tokenize(query):
        scores.update(c for c in index.get(word, []) if c in allowed)
    return scores.most_common(top_k)


if not SOURCE.exists():
    raise SystemExit(f"File illa: {SOURCE}")

records = json.loads(SOURCE.read_text(encoding="utf-8"))
index = build_index(records)
# step 5: index-a save pannu
(HERE / "index.json").write_text(json.dumps(index, indent=2), encoding="utf-8")

query = " ".join(sys.argv[1:]) or "React experience"
results = search(query, index, records, owner_id="user_001")
by_id = {r["chunk_id"]: r for r in records}
print(f"Query: {query}")
if not results:
    print("Match illa")
for chunk_id, score in results:
    r = by_id[chunk_id]
    print(chunk_id, "score", score, "|", r["metadata"]["section"])
    print("  ", r["text"][:100].replace("\n", " "))