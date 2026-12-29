import base64              # PDF bytes-a text-a maatha
from pathlib import Path   # file path velaigal

from dotenv import load_dotenv  # .env file padikka
from google import genai        # Gemini SDK

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()

PDF = Path(__file__).with_name("sample.pdf")  # code irukka folder-la
PROMPT = (
    "Convert ONLY the first 2 pages of this document to Markdown. "
    "Keep headings, lists and tables. "
    "Write [page N] before each page. Do not add anything new."
)


def parse(path):
    # step 1: file irukkaa nu check
    if not path.exists():
        raise SystemExit(f"File illa: {path}")
    # step 2: PDF-a base64 text-a maathu
    data = base64.b64encode(path.read_bytes()).decode("utf-8")
    # step 3: PDF + kattalai rendaiyum anuppu
    reply = client.interactions.create(
        model="gemini-3.5-flash",
        input=[
            {"type": "document", "data": data, "mime_type": "application/pdf"},
            {"type": "text", "text": PROMPT},
        ],
    )
    if reply.status != "completed":  # paadhi badhil venaam
        raise SystemExit(f"Mudiyala: {reply.status}")
    return reply.output_text


markdown = parse(PDF)
# step 4: result-a sample.md-a save pannu
PDF.with_suffix(".md").write_text(markdown, encoding="utf-8")
print(markdown[:500])  # mudhal 500 ezhuththu mattum