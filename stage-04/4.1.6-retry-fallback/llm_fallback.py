from dotenv import load_dotenv
from google import genai

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()  # 429 / 5xx-ku SDK thaane retry pannum  # 429 / 5xx-ku SDK thaane retry pannum

MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]  # main, backup


def ask(question):
    for model in MODELS:
        try:
            reply = client.interactions.create(model=model, input=question, timeout=8)  # 20s-la badhil varalana adutha model
            return f"[{model}] {reply.output_text}"
        except Exception as e:
            code = getattr(e, "status_code", None) or getattr(e, "code", None)
            if code in (400, 401, 403):
                raise  # request / key thappu: model maathi payan illa
            print(f"{model} fail aachu, adutha model")
    return "Ippo badhil tharamudiyala. Apram try pannunga."


print(ask("What is a retry? One line."))
