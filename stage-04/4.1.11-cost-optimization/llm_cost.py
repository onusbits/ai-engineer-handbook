from dotenv import load_dotenv  # .env file padikka
from google import genai        # Gemini SDK

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()

# 10 lakh (1M) tokens-ku vilai, dollar-la. Example numbers mattum:
# unmai vilai-a pricing page-la paaththu maathunga
INPUT_PRICE = 0.50
OUTPUT_PRICE = 3.00


def ask(label, prompt):
    reply = client.interactions.create(
        model="gemini-3.5-flash-lite",  # sinna velaikku sinna model
        input=prompt,
        generation_config={
            "thinking_level": "low",   # kammiyaa yosikkum
            "max_output_tokens": 500,  # badhil-ku uchcha ellai
        },
    )
    # step 1: evlo tokens aachu
    usage = reply.usage
    input_tokens = usage.total_input_tokens
    # thinking tokens-um output vilai-la dhaan varum
    output_tokens = usage.total_output_tokens + (usage.total_thought_tokens or 0)
    # step 2: selavu kanakku
    cost = (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / 1_000_000
    print(f"{label}: in={input_tokens} out={output_tokens} ${cost:.6f}")


# ore kelvi: neela prompt vs churukkamaana prompt
ask("long ", "Hello there. I hope you are doing well today. I run a small hotel "
             "and I was wondering if you could kindly tell me, in detail, "
             "some ways to reduce booking cancellations.")
ask("short", "Give 3 short ways to reduce hotel booking cancellations.")