# Topic: 3.3.3 Speech - pipeline: speech-to-text -> LLM answer.
# Run: uv run stage-03/3.3.3-speech/voice_pipeline.py path/to/question.wav
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

from genai_common import MODEL, ask, client, need_arg
from google.genai import types

path = need_arg("audio path")

# 1. STT: audio -> text
stt = client().models.generate_content(
    model=MODEL,
    contents=[types.Part.from_bytes(data=path.read_bytes(), mime_type="audio/wav"),
              "Transcribe exactly. Return only the text."])
question = (stt.text or "").strip()
if not question:
    sys.exit("No speech heard in the audio - nothing to answer.")
print("heard :", question)

# 2. LLM: text -> short answer (keep it short, spoken answers must be brief)
answer, _ = ask(question, system="Hotel assistant. Max 2 short sentences.")
print("answer:", answer)

# 3. TTS would go here: send 'answer' to a text-to-speech service and play the audio.
