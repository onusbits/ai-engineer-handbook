import asyncio

from dotenv import load_dotenv
from google import genai

load_dotenv()  # .env-la irukka key-a edukkum
client = genai.Client()


async def ask(question):
    # client.aio = async version
    reply = await client.aio.interactions.create(
        model="gemini-3.5-flash-lite",
        input=question,
    )
    return reply.output_text


async def main():
    # rendu kelviyum ore neram pogum
    answers = await asyncio.gather(
        ask("What is an API? One line."),
        ask("What is a token? One line."),
    )
    for answer in answers:
        print(answer)


asyncio.run(main())