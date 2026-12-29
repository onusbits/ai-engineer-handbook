# Hotel Assistant AI

A small terminal assistant built with the Gemini API. Practice project with dummy data.

## What it does

| You type | What happens | File |
|---|---|---|
| a normal question | streaming answer with chat memory | `chat.py` |
| `/rooms <question>` | the model calls a tool to check free rooms | `tools.py` |
| `/book <details>` | details become validated JSON, then a draft | `booking.py` |
| `exit` | quits | `main.py` |

Nothing is really booked.

## Setup and run

1. Create `.env` with `GEMINI_API_KEY=your-key` (never commit it).
2. Optional: `GEMINI_MODEL`, `GEMINI_FALLBACK_MODEL`.
3. Run:

```bash
uv sync
uv run pytest
uv run hotel-assistant-ai
```

## Try

- `My name is Arun.` then `What is my name?`
- `/rooms is a double room free on 2026-12-20?`
- `/book double room for 2 on Dec 20`
- `/book single room for 3 on Dec 20` (should report too many guests)

## When something fails

1. The SDK retries busy responses; a dropped chat stream is retried twice.
2. Then the backup model is tried (rate limit, server or network errors only).
3. Chat never restarts after part of an answer is on screen.
4. The user sees a short message; details go to `app.log`.

`app.log` records task, model, time and tokens. It does not record your messages
in the usage lines.

## Safety choices

- The model only asks for a tool; our code checks the name and arguments.
- Booking output is validated with Pydantic and hotel rules.
- Unknown data is reported as "no data", never guessed.

## Known limits

- Room data is hard-coded.
- `/rooms` and `/book` are not part of chat memory.
- No hotel documents (RAG), login or deployment yet.
