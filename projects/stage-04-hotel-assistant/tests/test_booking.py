from datetime import date
from types import SimpleNamespace as NS

from hotel_assistant_ai.booking import Booking, check_booking, extract_booking

TODAY = date(2026, 12, 6)  # fix date: test eppovum ore maari


def make(room="double", guests=2, check_in=date(2026, 12, 20)):
    return Booking(room=room, guests=guests, check_in=check_in)


def test_good_booking_has_no_problems():
    assert check_booking(make(), TODAY) == []


def test_missing_and_wrong_values_are_reported():
    assert len(check_booking(make(None, None, None), TODAY)) == 3
    assert check_booking(make("single", 2), TODAY)
    assert check_booking(make(check_in=date(2026, 1, 1)), TODAY)


def test_model_json_is_validated():
    reply = NS(status="completed", output_text=make().model_dump_json())
    client = NS(interactions=NS(create=lambda **options: reply))
    assert extract_booking(client, "test-model", "hi", TODAY) == make()