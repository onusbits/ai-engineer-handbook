# Saved from the old handbook lesson (kept here so nothing is lost).
import base64, os
from anthropic import Anthropic

client = Anthropic()  # reads ANTHROPIC_API_KEY
with open("bill.jpg", "rb") as f:
    data = base64.standard_b64encode(f.read()).decode()

response = client.messages.create(
    model=os.environ["MODEL_NAME"],  # any vision-capable model
    max_tokens=500,
    messages=[{"role": "user", "content": [
        {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": data}},
        {"type": "text", "text": "Return JSON with vendor, date, total. Use null if unreadable."},
    ]}],
)
print(response.content[0].text)
