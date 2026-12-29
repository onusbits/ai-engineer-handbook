import time  # evlo neram aachu nu alakka

from dotenv import load_dotenv  # .env file padikka
from google import genai        # Gemini SDK

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()      # provider key gateway-kitta mattum

# app-oda key -> (app peyar, anumadhi irukka models); demo keys
APPS = {
    "key-chat": ("chatbot", ["fast"]),
    "key-report": ("reports", ["fast", "smart"]),
}
# app-ku theriyuradhu alias mattum; unmai model inga
MODELS = {"fast": "gemini-3.5-flash-lite", "smart": "gemini-3.6-flash"}


def gateway(app_key, alias, question):
    # step 1: yaaru nu check
    if app_key not in APPS:
        return "401 unknown key"
    name, allowed = APPS[app_key]
    # step 2: indha model use panna anumadhi irukkaa
    if alias not in allowed:
        return "403 model not allowed"
    # step 3: provider-ku anuppu
    model = MODELS[alias]
    start = time.perf_counter()
    try:
        reply = client.interactions.create(model=model, input=question)
    except Exception as error:
        print(f"log: {name} {model} FAIL {type(error).__name__}")
        return "502 model call failed"
    # step 4: log (key-a print pannaadheenga)
    print(f"log: {name} {model} {time.perf_counter() - start:.1f}s")
    return reply.output_text


print(gateway("key-chat", "fast", "Say hello to a hotel guest in one line."))
print(gateway("key-chat", "smart", "Write a sales report."))
print(gateway("key-wrong", "fast", "Hello"))
print(gateway("key-report", "smart", "Name one hotel KPI in one line."))