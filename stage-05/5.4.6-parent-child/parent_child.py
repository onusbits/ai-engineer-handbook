import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, collection, retrieve  # noqa: E402

question = sys.argv[1] if len(sys.argv) > 1 else "What frontend skills does the candidate have?"

# step 1: sinna chunk-a (child) vechu thedu; sinnadhu dhaan nalla match aagum
children = retrieve(question, k=3)
if not children:
    raise SystemExit("Match illa")

# step 2: child-oda parent (muzhu section) edu; ore section-a oru thadava mattum
parents, seen = [], set()
for child in children:
    if child["section"] in seen:
        continue
    seen.add(child["section"])
    found = collection.get(where={"section": child["section"]})
    parents.append({"section": child["section"], "text": "\n".join(found["documents"])})

for child, parent in zip(children, parents):
    print(f"Child  ({len(child['text'])} chars): {child['text'][:60]!r}")
    print(f"Parent ({len(parent['text'])} chars): section {parent['section']!r}")

# step 3: LLM-ku parent-a kudu; adhigam context kidaikkum
context = "\n\n".join(f"[{p['section']}] {p['text']}" for p in parents)
print("\n" + ask(f"""Answer using only the context. If the answer is not there, say you do not know.

Context:
{context}

Question: {question}"""))
