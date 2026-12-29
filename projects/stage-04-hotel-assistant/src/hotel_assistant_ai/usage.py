"""Log time and tokens for every model call (cost paarkka)."""

import logging
import time

logger = logging.getLogger(__name__)


def log_usage(task: str, model: str, usage, start: float) -> None:
    # user message-a log panna maattom: privacy
    logger.info(
        "%s model=%s time=%.1fs input=%s output=%s thought=%s",
        task,
        model,
        time.perf_counter() - start,
        getattr(usage, "total_input_tokens", None),
        getattr(usage, "total_output_tokens", None),
        getattr(usage, "total_thought_tokens", None),
    )
