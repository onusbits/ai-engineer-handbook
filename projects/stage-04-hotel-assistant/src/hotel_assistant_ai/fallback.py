"""Try the backup model when the main model is busy or failing."""

import logging
from collections.abc import Iterator

logger = logging.getLogger(__name__)

BUSY_CODES = {429, 500, 502, 503, 504}  # rate limit / server problem
NETWORK_ERRORS = {"APIConnectionError", "APITimeoutError"}


def can_fall_back(error: Exception) -> bool:
    """Vera model try panna udhavum errors mattum."""
    if isinstance(error, RuntimeError):  # reply mudiyala
        return True
    if type(error).__name__ in NETWORK_ERRORS:
        return True
    return getattr(error, "status_code", None) in BUSY_CODES


def with_fallback(call, models: list[str]):
    """Run call(model). For normal (non-streaming) requests."""
    for model in models:
        try:
            return call(model)
        except Exception as error:
            # kadaisi model, illana namma thappu (400, 401): error-a veliya vidu
            if model == models[-1] or not can_fall_back(error):
                raise
            logger.warning("%s failed (%s), trying backup", model, error)


def stream_with_fallback(session, message: str, models: list[str]) -> Iterator[str]:
    """Same idea for streaming chat."""
    for model in models:
        session.model = model  # history appadiye irukkum
        shown = False
        try:
            for piece in session.stream_reply(message):
                shown = True
                yield piece
            return
        except Exception as error:
            # paadhi badhil kaattiyaachuna marupadi aarambikka koodaadhu
            if shown or model == models[-1] or not can_fall_back(error):
                raise
            logger.warning("%s failed (%s), trying backup", model, error)
