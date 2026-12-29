# Topic: 3.3.2 Audio - the model listens to audio directly.
# Run: uv run stage-03/3.3.2-audio/audio_summary.py path/to/call.mp3
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import MODEL, client, need_arg
from google.genai import types

path = need_arg("audio path")
mime = {".wav": "audio/wav", ".mp3": "audio/mp3"}.get(path.suffix.lower(), "audio/mp3")
resp = client().models.generate_content(
    model=MODEL,
    contents=[types.Part.from_bytes(data=path.read_bytes(), mime_type=mime),
              "Summarize this call in 2 lines. Then list any action items."])
print(resp.text)
# Long audio: cut into chunks with small overlap, summarize each, then combine.
