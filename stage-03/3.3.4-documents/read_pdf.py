# Topic: 3.3.4 Documents - PDF -> JSON -> code check -> save or human review.
# Run: uv run stage-03/3.3.4-documents/read_pdf.py path/to/invoice.pdf
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

import json

from genai_common import MODEL, client, need_arg
from google.genai import types

path = need_arg("pdf path")
resp = client().models.generate_content(
    model=MODEL,
    contents=[types.Part.from_bytes(data=path.read_bytes(), mime_type="application/pdf"),
              'Extract JSON: {"invoice_no": "", "total": 0, "currency": ""}'],
    config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0))

data = json.loads(resp.text)
# Code check: model output is a suggestion, not a fact.
if isinstance(data.get("total"), (int, float)) and data.get("invoice_no"):
    print("OK, save:", data)
else:
    print("Needs human review:", data)
