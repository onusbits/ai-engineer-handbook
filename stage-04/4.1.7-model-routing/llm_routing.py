from dotenv import load_dotenv  # .env file padikka
from google import genai
from google.genai import types        # Gemini SDK

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()

CHEAP = "gemini-3.5-flash-lite"  # sinna velaikku
STRONG = "gemini-3.6-flash"      # kashtamaana velaikku


def pick_model(task):
    # simple rule: task vagaiya vechu model therindhedu
    if task in ("classify", "translate"):
        return CHEAP
    return STRONG  # theriyaadha task-um inga


def ask(task, text):
    model = pick_model(task)  # mudhalla model mudivu
    reply = client.interactions.create(model=model, input=text, timeout=60)  # hang aagaama irukka
    print(f"{task} -> {model}")  # endha model nu kaattu
    print(reply.output_text)


# onnu sinna velai, onnu periya velai
ask("classify", "Reply with one word, booking or complaint: 'AC is not working'")
ask("plan", "Give a 3-step plan to reduce hotel booking cancellations.")