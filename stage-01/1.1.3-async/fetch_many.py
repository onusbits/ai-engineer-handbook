# Topic: 1.1.3 Async Python
# Run: uv run stage-01/1.1.3-async/fetch_many.py
# Use case: call 3 slow APIs (for example 3 LLM calls). No real API, we fake the wait.
import asyncio
import time


async def fake_api_call(name: str) -> str:
    await asyncio.sleep(0.5)  # waiting for network. Other tasks can run now.
    return f"{name} done"


async def one_by_one() -> list[str]:
    results = []
    for name in ["A", "B", "C"]:
        results.append(await fake_api_call(name))  # waits for each call
    return results


async def all_together() -> list[str]:
    # gather starts all 3 calls at the same time
    return await asyncio.gather(
        fake_api_call("A"), fake_api_call("B"), fake_api_call("C")
    )


async def main() -> None:
    start = time.perf_counter()
    print(await one_by_one())
    print(f"One by one   : {time.perf_counter() - start:.1f} sec")

    start = time.perf_counter()
    print(await all_together())
    print(f"All together : {time.perf_counter() - start:.1f} sec")


if __name__ == "__main__":
    asyncio.run(main())
