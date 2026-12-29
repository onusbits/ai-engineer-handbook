import logging
import time
from types import SimpleNamespace as NS

from hotel_assistant_ai.usage import log_usage


def test_tokens_are_logged(caplog):
    usage = NS(total_input_tokens=10, total_output_tokens=5, total_thought_tokens=2)
    with caplog.at_level(logging.INFO):
        log_usage("chat", "test-model", usage, time.perf_counter())
    assert "input=10 output=5 thought=2" in caplog.text
