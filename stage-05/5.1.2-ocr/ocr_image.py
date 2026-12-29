import base64              # image bytes-a text-a maatha
from pathlib import Path   # file path velaigal

from dotenv import load_dotenv  # .env file padikka
from google import genai        # Gemini SDK

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()

IMAGE = Path(__file__).with_name("scan.png")  # code irukka folder-la
PROMPT = (
    "Extract all text from this image exactly as written. "
    "Keep the line order and write tables as Markdown. "
    "Do not fix spelling or numbers. Write [unclear] if you cannot read."
)


def ocr(path):
    # step 1: file irukkaa nu check
    if not path.exists():
        raise SystemExit(f"File illa: {path}")
    # step 2: image-a base64 text-a maathu
    data = base64.b64encode(path.read_bytes()).decode("utf-8")
    # step 3: image + instruction rendaiyum anuppu
    reply = client.interactions.create(
        model="gemini-3.8-flash",
        input=[
            {"type": "image", "data": data, "mime_type": "image/jpeg"},
            {"type": "text", "text": PROMPT},
        ],
    )
    if reply.status != "completed":  # paadhi answer venaam
        raise SystemExit(f"Mudiyala: {reply.status}")
    return reply.output_text


text = ocr(IMAGE)
# step 4: result-a scan.txt-la save pannu
IMAGE.with_suffix(".txt").write_text(text, encoding="utf-8")
# step 5: padikka mudiyaadha idam evlo nu sollu
print(text[:500])
print("Unclear spots:", text.count("[unclear]"))