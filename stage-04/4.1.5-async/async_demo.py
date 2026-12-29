import asyncio
import time


async def ask(name):
    await asyncio.sleep(2)  # API badhil-ku wait panra maari
    return f"{name} done"


async def main():
    start = time.perf_counter()
    # moonu velaiyum ore neram kaathirukkum
    results = await asyncio.gather(ask("A"), ask("B"), ask("C"))
    print(results)
    print(f"{time.perf_counter() - start:.0f} seconds")


asyncio.run(main())