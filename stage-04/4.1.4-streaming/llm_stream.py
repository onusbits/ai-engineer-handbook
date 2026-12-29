from dotenv import load_dotenv
from google import genai

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()

stream = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Explain streaming in 3 short lines.",
    stream=True,  # idhu dhaan mukkiyam
)

for event in stream:
    # text thundu vandhaa mattum print pannu
    if event.event_type == "step.delta" and event.delta.type == "text":
        print(event.delta.text, end="", flush=True)

print()