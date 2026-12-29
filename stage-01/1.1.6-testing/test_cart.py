# Topic: 1.1.6 Testing with pytest
# Run: uv run pytest stage-01/1.1.6-testing -v
# Use case: make sure the bill calculation never breaks when we change code
import pytest

from cart import add_gst


def test_add_gst_default_rate():
    assert add_gst(100) == 118.0


@pytest.mark.parametrize("amount, expected", [(0, 0.0), (50, 59.0), (200, 236.0)])
def test_add_gst_many_values(amount, expected):  # one test, many inputs
    assert add_gst(amount) == expected


def test_negative_amount_fails():
    with pytest.raises(ValueError):  # we expect this error
        add_gst(-1)
