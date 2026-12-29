from resume_rag.ingest import build_chunks, find_private_data

RESUME = """SUMMARY
Frontend developer.
SKILLS:
React, Next.js
Python
EXPERIENCE
Built dashboards at a startup.
"""


def test_sections_become_metadata():
    chunks = build_chunks(RESUME)
    assert {c["section"] for c in chunks} == {"summary", "skills", "experience"}


def test_ids_are_stable():
    # thirumba run pannaalum same id; upsert duplicate aagaadhu
    first = [c["id"] for c in build_chunks(RESUME)]
    assert first == [c["id"] for c in build_chunks(RESUME)]
    assert len(first) == len(set(first))


def test_private_data_detected():
    assert find_private_data("mail me: a@b.com") == ["email"]
    assert "phone" in find_private_data("call 98765 43210")
    assert find_private_data("React and Python") == []
