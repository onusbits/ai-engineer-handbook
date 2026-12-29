import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # rag_common.py inga irukku
from rag_common import ask, retrieve  # noqa: E402

# oru sample chat; real app-la idhu user-oda pazhaya messages
history = [("What projects has the candidate built?", "A dashboard with React and an admin panel.")]
followup = sys.argv[1] if len(sys.argv) > 1 else "Which of them used Next.js?"

# step 1: follow-up question-a thaniya purira question-a maathu
chat = "\n".join(f"User: {q}\nAssistant: {a}" for q, a in history)
standalone = ask(f"""Rewrite the last question as a standalone search question.
Use the chat to replace words like it, them, he, she. Reply with the question only.

Chat:
{chat}

Last question: {followup}""")
print("Original :", followup)
print("Rewritten:", standalone)

# step 2: rendu search-um paaru
for title, query in [("Rewrite illaama", followup), ("Rewrite-oda", standalone)]:
    print(f"\n{title}:")
    results = retrieve(query, k=3)
    if not results:
        print("  Match illa")
    for c in results:
        print(f"  {c['score']:.3f} | {c['section']} | {c['text'][:60]!r}")
