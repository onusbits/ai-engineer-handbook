# Saved from the old handbook lesson (kept here so nothing is lost).
import asyncio, os, random, httpx

URL = os.environ["LLM_URL"]
HEADERS = {"Authorization": f"Bearer {os.environ['LLM_API_KEY']}"}

async def call_llm(client: httpx.AsyncClient, payload: dict, attempts: int = 3) -> dict:
    for i in range(attempts):
        last = i == attempts - 1
        try:
            r = await client.post(URL, headers=HEADERS, json=payload, timeout=30)
        except httpx.TransportError:
            if last:
                raise
        else:
            if r.status_code != 429 and r.status_code < 500:
                r.raise_for_status()
                return r.json()
            if last:
                r.raise_for_status()
        await asyncio.sleep(2 ** i + random.random())
