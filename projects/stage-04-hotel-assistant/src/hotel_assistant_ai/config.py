import os  # environment variables padikka
from dataclasses import dataclass

from dotenv import load_dotenv  # .env file padikka

load_dotenv()


@dataclass(frozen=True)  # settings-a naduvula maatha mudiyaadhu
class Settings:
    api_key: str
    model: str
    fallback_model: str


def load_settings() -> Settings:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:  # key illana aarambaththileye niruththu
        raise SystemExit("GEMINI_API_KEY is missing in .env")
    # model peyar .env-la maathalaam; illana default
    return Settings(
        api_key,
        os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
        # main model busy-na idhu
        os.getenv("GEMINI_FALLBACK_MODEL", "gemini-3.5-flash-lite"),
    )