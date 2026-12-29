# Topic: 1.2.5 WebSockets (client). Start chat_server.py first.
import asyncio

import websockets


async def main() -> None:
    async with websockets.connect("ws://127.0.0.1:8000/ws") as ws:
        for text in ["hello", "how are you"]:
            await ws.send(text)
            print(await ws.recv())  # reply comes on the same open connection


if __name__ == "__main__":
    asyncio.run(main())
