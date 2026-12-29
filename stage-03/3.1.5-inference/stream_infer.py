# Topic: 3.1.5 Inference - measure time to first token vs total time.
# Run: uv run stage-03/3.1.5-inference/stream_infer.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

import time

from genai_common import MODEL, client

start = time.perf_counter()
first = None
chars = 0
for chunk in client().models.generate_content_stream(
        model=MODEL, contents="Write 3 tips for a hotel front desk."):
    if first is None:
        first = time.perf_counter() - start     # user sees text from here
    chars += len(chunk.text or "")
    print(chunk.text or "", end="", flush=True)

total = time.perf_counter() - start
print(f"\n\nfirst token: {first:.2f}s | total: {total:.2f}s | {chars} chars")
# Streaming does not make the model faster. It only makes the wait feel shorter.
