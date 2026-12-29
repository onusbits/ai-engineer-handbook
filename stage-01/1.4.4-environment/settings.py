# Topic: 1.4.4 Environment management
# Setup once: uv add python-dotenv     (python-dotenv is already in your project)
# Run: uv run stage-01/1.4.4-environment/settings.py
# Use case: DB url and API keys must NOT be written in code. They come from the environment.
import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()  # reads the .env file (if present) into environment variables


@dataclass(frozen=True)  # frozen = cannot be changed after creation
class Settings:
    app_env: str
    db_url: str
    debug: bool
    api_key_set: bool  # we never print the real key


def load_settings() -> Settings:
    return Settings(
        app_env=os.environ.get("APP_ENV", "development"),  # default if missing
        db_url=os.environ.get("DB_URL", "sqlite:///local.db"),
        debug=os.environ.get("DEBUG", "false").lower() == "true",  # text -> bool
        api_key_set=bool(os.environ.get("API_KEY")),
    )


def main() -> None:
    print(load_settings())


if __name__ == "__main__":
    main()
