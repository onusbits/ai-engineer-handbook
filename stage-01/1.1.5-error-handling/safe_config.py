# Topic: 1.1.5 Error handling
# Run: uv run stage-01/1.1.5-error-handling/safe_config.py
# Use case: read a settings JSON text. It can be broken, or a value can be missing.
import json


class ConfigError(Exception):
    """Our own error type, so callers know exactly what went wrong."""


def read_port(text: str) -> int:
    try:
        data = json.loads(text)  # may raise JSONDecodeError
        port = int(data["port"])  # may raise KeyError or ValueError
    except json.JSONDecodeError as error:
        raise ConfigError("Config is not valid JSON") from error
    except KeyError as error:
        raise ConfigError("Config has no 'port'") from error
    except ValueError as error:
        raise ConfigError("'port' must be a number") from error
    else:
        return port  # runs only when no error happened
    finally:
        print("  (finished reading config)")  # always runs


def main() -> None:
    samples = ['{"port": "8000"}', "{bad json", '{"host": "x"}', '{"port": "abc"}']
    for text in samples:
        try:
            print("Port:", read_port(text))
        except ConfigError as error:
            print("Config problem:", error)


if __name__ == "__main__":
    main()
