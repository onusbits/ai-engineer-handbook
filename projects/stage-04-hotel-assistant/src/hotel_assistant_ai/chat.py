import logging  # nadandhadha pathivu panna
import random
import time     # neram alakka
from collections.abc import Iterator

from hotel_assistant_ai.prompts import SYSTEM_PROMPT
from hotel_assistant_ai.usage import log_usage

logger = logging.getLogger(__name__)

MAX_RETRIES = 2  # SDK already retries 429/503; this covers dropped streams


class ChatSession:
    """One conversation with one user."""

    def __init__(self, client, model: str):
        self.client = client      # veliyila irundhu varudhu: test easy
        self.model = model
        self.previous_id = None   # munnaadi turn-oda ID

    def stream_reply(self, message: str) -> Iterator[str]:
        options = {
            "model": self.model,
            "input": message,
            "system_instruction": SYSTEM_PROMPT,  # ovvoru turn-um anuppanum
            "stream": True,
        }
        if self.previous_id:  # pazhaya pechai nyaabagam vechukka
            options["previous_interaction_id"] = self.previous_id

        start = time.perf_counter()
        for attempt in range(MAX_RETRIES + 1):
            interaction_id = status = usage = None
            shown = False  # text already sent to the user?
            for event in self.client.interactions.create(**options):
                if event.event_type == "interaction.created":
                    interaction_id = event.interaction.id
                elif event.event_type == "step.delta" and event.delta.type == "text":
                    shown = True
                    yield event.delta.text  # thundu vandhadhum anuppu
                elif event.event_type == "interaction.completed":
                    status = event.interaction.status
                    usage = getattr(event.interaction, "usage", None)

            if status == "completed":
                self.previous_id = interaction_id  # success aana mattum save
                log_usage("chat", self.model, usage, start)
                return
            # Retry only a stream that ended with no completion and no text shown.
            if status is not None or shown or attempt == MAX_RETRIES:
                raise RuntimeError(f"Reply not completed: {status}")
            delay = 2**attempt + random.uniform(0, 0.5)  # 1s, 2s + jitter
            logger.warning("stream ended early, retry %d in %.1fs", attempt + 1, delay)
            time.sleep(delay)
