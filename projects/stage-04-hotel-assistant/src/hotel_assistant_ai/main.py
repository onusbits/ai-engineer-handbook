import logging
from datetime import date

from google import genai  # Gemini SDK
from google.genai import types

from hotel_assistant_ai.booking import check_booking, extract_booking
from hotel_assistant_ai.chat import ChatSession
from hotel_assistant_ai.config import load_settings
from hotel_assistant_ai.fallback import stream_with_fallback, with_fallback
from hotel_assistant_ai.tools import ask_about_rooms

logger = logging.getLogger(__name__)


def show_booking(client, models: list[str], text: str) -> None:
    today = date.today()
    booking = with_fallback(
        lambda model: extract_booking(client, model, text, today), models
    )
    problems = check_booking(booking, today)
    if problems:  # kurai irundhaa user-kitta sollu
        print("Please fix: " + "; ".join(problems))
    else:  # draft mattum; innum book aagala
        print(
            f"Draft: {booking.room} room, {booking.guests} guest(s), "
            f"{booking.check_in}. Nothing is booked yet."
        )


def main() -> None:
    # log-gal screen-la illaama app.log file-ku pogum
    logging.basicConfig(
        filename="app.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    settings = load_settings()
    client = genai.Client(
        api_key=settings.api_key,
        http_options=types.HttpOptions(
            timeout=60_000,  # ms: fail after 60s instead of hanging for minutes
            retry_options=types.HttpRetryOptions(
                attempts=3, initial_delay=1.0, max_delay=8.0
            ),
        ),
    )
    session = ChatSession(client, settings.model)
    models = [settings.model, settings.fallback_model]  # varisaiyaa try
    print("Hotel Assistant. Use '/rooms <question>', '/book <details>' or 'exit'.")

    while True:
        message = input("\nYou: ").strip()
        if message.lower() == "exit":
            break
        if not message:  # gaali message venaam
            continue
        try:
            if message.startswith("/rooms "):  # tool vazhi
                answer = with_fallback(
                    lambda model: ask_about_rooms(
                        client, model, message[7:], date.today()
                    ),
                    models,
                )
                print("Assistant: " + answer)
                continue
            if message.startswith("/book "):  # booking vazhi
                show_booking(client, models, message[6:])
                continue
            print("Assistant: thinking...", end="", flush=True)
            first = True
            for piece in stream_with_fallback(session, message, models):
                if first:  # replace the waiting note with the real reply
                    print("\rAssistant: " + " " * 11 + "\rAssistant: ", end="")
                    first = False
                print(piece, end="", flush=True)
            print()
        except Exception:  # user-ku simple message, vivaram log-la
            logger.exception("request failed")
            print("\nSorry, something went wrong. Please try again.")


if __name__ == "__main__":
    main()