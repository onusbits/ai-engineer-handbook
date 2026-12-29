from dotenv import load_dotenv    # .env file padikka
from google import genai          # Gemini SDK
from google.genai import types    # embedding settings

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()

THRESHOLD = 0.90  # idhukku mela irundhaa "ore kelvi"
cache = []        # (kelvi vector, badhil) jodigal


def embed(text):
    # kelvi-yoda artham-a numbers-a (vector) maathum
    result = client.models.embed_content(
        model="gemini-embedding-2",
        contents=f"task: sentence similarity | query: {text}",
        config=types.EmbedContentConfig(output_dimensionality=768),
    )
    return result.embeddings[0].values


def similarity(a, b):
    # vector length 1, adhanaala dot product = cosine similarity
    return sum(x * y for x, y in zip(a, b))


def ask(question):
    vector = embed(question)
    # step 1: cache-la romba kitta irukka pazhaya kelvi-a thedu
    scored = [(similarity(vector, old), answer) for old, answer in cache]
    score, answer = max(scored, default=(0.0, None))
    # step 2: porundhinaa model-a koopidaama badhil
    if score >= THRESHOLD:
        print(f"HIT  {score:.2f}")
        return answer
    # step 3: illaina model-a kelu
    print(f"MISS {score:.2f}")
    reply = client.interactions.create(model="gemini-3.5-flash-lite", input=question)
    # step 4: mulusaa vandha badhil mattum save pannu
    if reply.status == "completed":
        cache.append((vector, reply.output_text))
    return reply.output_text


# 2-vadhu kelvi 1-vadhu maariye; 3-vadhu vera vishayam
print(ask("What are your check-in timings? Answer in one line."))
print(ask("When can I check in? Answer in one line."))
print(ask("Is breakfast free in most hotels? Answer in one line."))