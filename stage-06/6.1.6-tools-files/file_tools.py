"""Files tool: model hotel_docs/ folder-la irukka .txt files mattum padikkalaam.

Path trick (../ , absolute path) block pannum.
"""
from pathlib import Path

DOCS = (Path(__file__).parent / "hotel_docs").resolve()
MAX_CHARS = 3000                                   # periya file context-a nirappaadhu


def list_documents():
    return {"documents": sorted(p.name for p in DOCS.glob("*.txt"))}


def read_document(name):
    path = (DOCS / name).resolve()                 # ../ irundhaalum real path-a maathum
    if path.parent != DOCS or path.suffix != ".txt":
        return {"error": "only .txt files inside hotel_docs are allowed"}
    if not path.exists():
        return {"error": f"file not found: {name}"}
    return {"name": name, "text": path.read_text(encoding="utf-8")[:MAX_CHARS]}


DECLARATIONS = [
    {
        "type": "function",
        "name": "list_documents",
        "description": "List the hotel document file names that can be read.",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "type": "function",
        "name": "read_document",
        "description": "Read one hotel document by file name, for example checkout_policy.txt.",
        "parameters": {
            "type": "object",
            "properties": {"name": {"type": "string", "description": "File name from list_documents"}},
            "required": ["name"],
        },
    },
]

FUNCTIONS = {"list_documents": list_documents, "read_document": read_document}
