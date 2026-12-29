import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, collection  # noqa: E402

MAX_CHUNKS = 6                         # cost kammi pannum; sample mattum

# step 1: chunks-lerndhu facts-a (subject, relation, object) aa edukkum
text = "\n".join(collection.get()["documents"][:MAX_CHUNKS])
reply = ask(f"""Extract facts from the text as triples.
Reply only with a JSON list of [subject, relation, object] lists. Max 15 triples. Use short names.

Text:
{text}""")
try:
    triples = json.loads(reply[reply.index("["): reply.rindex("]") + 1])
except ValueError:
    raise SystemExit(f"Triples puriyala: {reply}")

# step 2: graph kattu; ovvoru node-kum avanga thodarbu
graph = {}
for subject, relation, obj in triples:
    graph.setdefault(subject, []).append((relation, obj))
    graph.setdefault(obj, []).append((f"{relation} (reverse)", subject))
print(f"Triples: {len(triples)} | Nodes: {len(graph)}")

# step 3: oru node-lerndhu 2 hop nadandhu paar
start = sys.argv[1] if len(sys.argv) > 1 else triples[0][0]
if start not in graph:
    raise SystemExit(f"Node illa: {start}. Nodes: {list(graph)[:10]}")
print(f"\nFrom {start!r}:")
for relation, node in graph[start]:
    print(f"  {start} --{relation}--> {node}")
    for relation2, node2 in graph[node]:
        if node2 != start:
            print(f"      {node} --{relation2}--> {node2}")
