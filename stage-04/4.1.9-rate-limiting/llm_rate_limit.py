import time  # neram alakka

from dotenv import load_dotenv  # .env file padikka
from google import genai        # Gemini SDK

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()

CAPACITY = 2             # ore neraththula max 2 requests
REFILL_PER_SECOND = 0.1  # 10 second-ku 1 token thirumba varum
buckets = {}             # user -> (meedhi tokens, kadaisi neram)


def allow(user):
    now = time.monotonic()
    tokens, last = buckets.get(user, (CAPACITY, now))  # pudhu user: full
    # step 1: kadandha neraththukku tokens thirumba serkkum
    tokens = min(CAPACITY, tokens + (now - last) * REFILL_PER_SECOND)
    # step 2: 1 token irundhaa anumadhi, adhai kazhikkum
    allowed = tokens >= 1
    if allowed:
        tokens -= 1
    buckets[user] = (tokens, now)  # pudhu nilaimai save
    return allowed


def ask(user, question):
    # step 3: model call-ku MUNNAADI limit check
    if not allow(user):
        print(f"{user}: 429, konjam neram kazhichu try pannunga")
        return
    reply = client.interactions.create(
        model="gemini-3.5-flash-lite", input=question
    )
    print(f"{user}: {reply.output_text}")


# arun 3 thadava kekkuraar; meena-ku thani limit
for number in (1, 2, 3):
    ask("arun", f"Give hotel tip number {number} in one line.")
ask("meena", "Give one travel tip in one line.")