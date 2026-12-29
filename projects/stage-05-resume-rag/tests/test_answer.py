from conftest import FakeClient, FakeCollection
from resume_rag import config
from resume_rag.answer import answer, parse_citations


def test_parse_citations_flags_invalid():
    assert parse_citations("Yes [1] and [3] and [9]", 3) == ([1, 3], [9])


def test_no_chunks_skips_llm():
    client = FakeClient()
    result = answer(client, FakeCollection([0.95]), "favourite food?")
    assert result["answer"] == config.NO_ANSWER
    assert client.llm_calls == 0


def test_grounded_answer_has_sources():
    client = FakeClient("The candidate knows Python [1].")
    result = answer(client, FakeCollection([0.2]), "skills?")
    assert result["grounded"] is True
    assert result["sources"][0]["id"] == "skills_0"


def test_answer_without_citation_is_rejected():
    client = FakeClient("The candidate knows Python.")
    result = answer(client, FakeCollection([0.2]), "skills?")
    assert result["grounded"] is False
    assert result["answer"] == config.NO_ANSWER
