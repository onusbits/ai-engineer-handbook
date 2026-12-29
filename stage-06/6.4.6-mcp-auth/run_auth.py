import asyncio
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "6.4.1-mcp-client"))     # mcp_bridge.py inga irukku
from mcp_bridge import connect  # noqa: E402


# API key venaam. python run_auth.py
async def main():
    # step 1: 3 vidhamaana client: token illa, guest token, staff token
    for label, token in [("no token", ""), ("guest", "guest-123"), ("staff", "staff-456")]:
        print(f"\n=== {label} ===")
        async with connect(HERE / "auth_server.py", env={"HOTEL_TOKEN": token}) as session:
            for tool in ("hotel_info", "list_bookings"):
                result = await session.call_tool(tool, {})
                print(f"{tool}: isError={result.is_error} ->", result.content[0].text)


asyncio.run(main())
