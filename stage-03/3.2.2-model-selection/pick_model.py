# Topic: 3.2.2 Model selection - test 2-3 candidates on YOUR own test set.
# Run: GEMINI_MODELS="model-a,model-b" uv run stage-03/3.2.2-model-selection/pick_model.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

import os
import time

from genai_common import MODEL, client
from google.genai import types

TESTS = [("My room payment failed", "payment"), ("Book a room for Friday", "booking"),
         ("Card charged twice", "payment"), ("Any rooms on Monday?", "booking")]
MODELS = os.getenv("GEMINI_MODELS", MODEL).split(",")

for m in MODELS:
    ok, t0 = 0, time.perf_counter()
    for text, expected in TESTS:
        r = client().models.generate_content(
            model=m, contents=f"Classify as booking or payment. One word only.\n{text}",
            config=types.GenerateContentConfig(temperature=0, max_output_tokens=20))
        ok += expected in (r.text or "").lower()
    print(f"{m}: {ok}/{len(TESTS)} correct | {time.perf_counter() - t0:.1f}s total")
# Pick the cheapest model that passes your quality bar. Re-check every few months.
