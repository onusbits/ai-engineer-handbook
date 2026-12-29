# Topic: 3.3.1 Vision - ask a model about an image and get JSON back.
# Run: uv run stage-03/3.3.1-vision/read_image.py path/to/photo.jpg
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # find genai_common.py

import json

from genai_common import MODEL, client, need_arg
from google.genai import types

path = need_arg("image path")
mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
resp = client().models.generate_content(
    model=MODEL,
    contents=[types.Part.from_bytes(data=path.read_bytes(), mime_type=mime),
              'Describe this image. Return JSON: {"objects": [..], "text_in_image": ".."}'],
    config=types.GenerateContentConfig(response_mime_type="application/json"))

data = json.loads(resp.text)          # never trust blindly - parse, then check
if isinstance(data, list):            # model sometimes wraps the object in a list
    data = data[0] if data and isinstance(data[0], dict) else {}
print(data.get("objects"), "|", data.get("text_in_image"))
