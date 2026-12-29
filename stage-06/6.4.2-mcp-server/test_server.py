import asyncio
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "6.4.1-mcp-client"))     # mcp_bridge.py inga irukku
from mcp_bridge import connect  # noqa: E402


# API key venaam: Gemini illaama server-a direct-aa test pannrom (python test_server.py)
async def main():
    async with connect(HERE / "hotel_server.py") as session:
        tools = await session.list_tools()
        print("Tools:", [t.name for t in tools.tools])
        result = await session.call_tool("check_room", {"date": "2026-12-24", "room_type": "standard"})
        print("check_room ->", result.content[0].text)
        bad = await session.call_tool("check_room", {"date": "2026-01-01", "room_type": "standard"})
        print("no data date ->", bad.content[0].text)


asyncio.run(main())
