from datetime import date
from types import SimpleNamespace as NS

from hotel_assistant_ai.tools import ask_about_rooms, run_tool

ARGS = {"room": "double", "date": "2026-12-20"}


def test_tool_returns_free_rooms():
    assert run_tool("check_rooms", ARGS)["free"] == 3


def test_bad_requests_are_rejected():
    assert "error" in run_tool("delete_booking", {})
    assert "error" in run_tool("check_rooms", {**ARGS, "room": "suite"})
    assert "error" in run_tool("check_rooms", {**ARGS, "date": "tomorrow"})
    assert "error" in run_tool("check_rooms", {**ARGS, "date": "2027-01-01"})


def test_tool_result_goes_back_to_model():
    call = NS(type="function_call", name="check_rooms", arguments=ARGS, id="c1")
    replies = [
        NS(id="i1", steps=[call], status="requires_action"),
        NS(id="i2", steps=[], status="completed", output_text="3 rooms free"),
    ]
    sent = []

    def create(**options):
        sent.append(options)
        return replies.pop(0)

    client = NS(interactions=NS(create=create))
    answer = ask_about_rooms(client, "test-model", "Free?", date(2026, 12, 6))
    assert answer == "3 rooms free"
    assert sent[1]["previous_interaction_id"] == "i1"
    assert sent[1]["input"][0]["call_id"] == "c1"