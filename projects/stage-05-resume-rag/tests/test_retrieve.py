from conftest import FakeClient, FakeCollection
from resume_rag.retrieve import retrieve


def test_threshold_drops_weak_chunks():
    # distance 0.2 -> score 0.8 (keep); 0.9 -> score 0.1 (drop)
    chunks = retrieve(FakeClient(), FakeCollection([0.2, 0.9]), "skills?")
    assert [c["id"] for c in chunks] == ["skills_0"]
    assert round(chunks[0]["score"], 2) == 0.8
