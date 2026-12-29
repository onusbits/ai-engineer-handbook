# Saved from the old handbook lesson (kept here so nothing is lost).
from xml.sax.saxutils import escape, quoteattr

# 1. sample data (real app-la database-la irundhu varum)
USER = {"name": "Ravi", "role": "employee"}
ROOMS = [
    {"name": "Blue", "seats": 4, "free": True},
    {"name": "Green", "seats": 8, "free": True},
]
DOCS = [
    {"source": "policy.md", "text": "Max booking is 2 hours."},
    {"source": "notice.md", "text": "Green room <closed> on Sunday."},
]

def build_context(question):
    # ovvoru vagai information-um thani tag-kulla
    parts = ["<user>",
             f"name: {escape(USER['name'])}",
             f"role: {escape(USER['role'])}",
             "</user>", "<rooms>", "name | seats | free"]
    for r in ROOMS:
        parts.append(f"{escape(r['name'])} | {r['seats']} | {'yes' if r['free'] else 'no'}")
    parts += ["</rooms>", "<documents>"]
    for i, d in enumerate(DOCS, 1):
        # id, source irundhaa model "enga irundhu eduthen" nu solla mudiyum
        parts.append(f'<document id="{i}" source={quoteattr(d["source"])}>')
        parts.append(escape(d["text"]))  # < > tag-a udaikkaadhu
        parts.append("</document>")
    # kelvi kadaisila
    parts += ["</documents>", f"<question>{escape(question)}</question>"]
    return "\n".join(parts)

print(build_context("Which room fits 6 people?"))
