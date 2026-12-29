# Topic: 1.4.5 Logging
# Run: uv run stage-01/1.4.5-logging/log_demo.py
# Use case: know what the app did, and why it failed, without a debugger
import json
import logging

# One setup at the start of the app. %(...)s fields are filled for every message.
logging.basicConfig(
    level=logging.INFO,  # DEBUG messages are hidden at this level
    format="%(levelname)s | %(name)s | %(message)s",
)
log = logging.getLogger("orders")  # one logger per module, named by area


def pay(amount: int) -> None:
    log.debug("this DEBUG line is hidden")
    log.info("payment started amount=%s", amount)  # use %s, not f-strings
    try:
        if amount <= 0:
            raise ValueError("amount must be positive")
        log.info("payment done")
    except ValueError:
        log.exception("payment failed")  # ERROR + full traceback


class JsonFormatter(logging.Formatter):
    """Machine-readable logs: easy to search in tools like CloudWatch or Datadog."""

    def format(self, record: logging.LogRecord) -> str:
        return json.dumps({"level": record.levelname, "logger": record.name, "msg": record.getMessage()})


def main() -> None:
    pay(500)
    pay(0)  # this one fails, so we see log.exception()
    log.warning("stock is low")
    # Show the same message as JSON
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    json_log = logging.getLogger("json_demo")
    json_log.propagate = False
    json_log.addHandler(handler)
    json_log.setLevel(logging.INFO)
    json_log.info("order created")


if __name__ == "__main__":
    main()
