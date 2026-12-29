# Topic: 2.1.5 Model serving (step 3: call the API)
# Run: uv run stage-02/2.1.5-serving/call_api.py   (API from step 2 must be running)
# Use case: what the booking website does behind the scenes
# No extra package needed (uses Python's built-in urllib)

import json
import urllib.request

URL = "http://127.0.0.1:8000"


def post(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        URL + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        return json.load(resp)


print("health :", json.load(urllib.request.urlopen(URL + "/health", timeout=5)))
print("risky  :", post("/predict", {"lead_days": 100, "prev_cancels": 2}))
print("safe   :", post("/predict", {"lead_days": 3, "prev_cancels": 0}))
