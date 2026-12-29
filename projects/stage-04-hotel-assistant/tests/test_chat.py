from types import SimpleNamespace as NS  # fake objects seiya

import pytest

from hotel_assistant_ai.chat import ChatSession


class FakeClient:
    """Pretends to be Gemini, so tests use no API quota."""

    def __init__(self, status="completed"):
        self.status = status
        self.calls = []  # enna anuppinom nu save
        self.interactions = self

    def create(self, **options):
        self.calls.append(options)
        yield NS(event_type="interaction.created", interaction=NS(id="id-1"))
        for text in ("Hel", "lo"):
            yield NS(event_type="step.delta", delta=NS(type="text", text=text))
        yield NS(event_type="interaction.completed",
                 interaction=NS(status=self.status))


def test_reply_is_streamed_and_history_kept():
    client = FakeClient()
    session = ChatSession(client, "test-model")
    assert "".join(session.stream_reply("Hi")) == "Hello"
    list(session.stream_reply("Again"))
    # 2-vadhu call-la mudhal turn ID pogudhaa
    assert client.calls[1]["previous_interaction_id"] == "id-1"


def test_failed_reply_is_not_saved():
    session = ChatSession(FakeClient(status="failed"), "test-model")
    with pytest.raises(RuntimeError):
        list(session.stream_reply("Hi"))
    assert session.previous_id is None

class DroppingClient:
    """First `drops` streams end without interaction.completed."""

    def __init__(self, drops, partial=False):
        self.drops, self.partial = drops, partial
        self.calls = []
        self.interactions = self

    def create(self, **options):
        self.calls.append(options)
        yield NS(event_type="interaction.created", interaction=NS(id=f"id-{len(self.calls)}"))
        if len(self.calls) <= self.drops:
            if self.partial:
                yield NS(event_type="step.delta", delta=NS(type="text", text="Hel"))
            return  # stream ends early
        yield NS(event_type="step.delta", delta=NS(type="text", text="Hello"))
        yield NS(event_type="interaction.completed", interaction=NS(status="completed"))


def test_retry_then_success(monkeypatch):
    monkeypatch.setattr("hotel_assistant_ai.chat.time.sleep", lambda s: None)
    client = DroppingClient(drops=2)
    session = ChatSession(client, "test-model")
    assert "".join(session.stream_reply("Hi")) == "Hello"
    assert len(client.calls) == 3
    assert session.previous_id == "id-3"


def test_gives_up_after_two_retries(monkeypatch):
    monkeypatch.setattr("hotel_assistant_ai.chat.time.sleep", lambda s: None)
    client = DroppingClient(drops=99)
    session = ChatSession(client, "test-model")
    with pytest.raises(RuntimeError):
        list(session.stream_reply("Hi"))
    assert len(client.calls) == 3
    assert session.previous_id is None


def test_no_retry_after_partial_text(monkeypatch):
    monkeypatch.setattr("hotel_assistant_ai.chat.time.sleep", lambda s: None)
    client = DroppingClient(drops=1, partial=True)
    session = ChatSession(client, "test-model")
    with pytest.raises(RuntimeError):
        list(session.stream_reply("Hi"))
    assert len(client.calls) == 1
    assert session.previous_id is None
