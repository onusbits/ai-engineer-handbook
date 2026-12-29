import pytest

from hotel_assistant_ai.fallback import stream_with_fallback, with_fallback

MODELS = ["main", "backup"]


class ApiError(Exception):
    def __init__(self, status_code):
        self.status_code = status_code


def fail_on_main(code):
    def call(model):
        if model == "main":
            raise ApiError(code)
        return model

    return call


def test_busy_model_uses_backup():
    assert with_fallback(fail_on_main(429), MODELS) == "backup"


def test_bad_request_is_not_hidden():
    with pytest.raises(ApiError):
        with_fallback(fail_on_main(400), MODELS)


class FakeSession:
    def __init__(self, text_before_error):
        self.model, self.partial = "main", text_before_error

    def stream_reply(self, message):
        if self.model == "main":
            if self.partial:
                yield "Hel"
            raise ApiError(503)
        yield "Hello"


def test_stream_uses_backup_when_nothing_shown():
    assert list(stream_with_fallback(FakeSession(False), "Hi", MODELS)) == ["Hello"]


def test_stream_does_not_restart_after_text():
    with pytest.raises(ApiError):
        list(stream_with_fallback(FakeSession(True), "Hi", MODELS))
