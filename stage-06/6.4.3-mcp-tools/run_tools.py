import asyncio
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "6.4.1-mcp-client"))     # mcp_bridge.py inga irukku
from mcp_bridge import connect  # noqa: E402


# API key venaam. python run_tools.py
async def main():
    async with connect(HERE / "tools_server.py") as session:
        # step 1: tool schema paarunga: type hints + Field-la irundhu thaane vandhuchu
        for tool in (await session.list_tools()).tools:
            hint = tool.annotations.read_only_hint if tool.annotations else None
            print(f"\n{tool.name} | readOnlyHint={hint} | {tool.description}")
            print(json.dumps(tool.input_schema["properties"], indent=2))

        # step 2: sariyaana call, appuram room theerndha pinnaadi call (error)
        print("\n--- calls ---")
        for date, room in [("2026-12-24", "standard"), ("2026-12-24", "deluxe")]:
            result = await session.call_tool("book_room", {"date": date, "room_type": room})
            print(f"book_room {room}: isError={result.is_error} ->", result.content[0].text)


asyncio.run(main())
