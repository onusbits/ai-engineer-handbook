import asyncio
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))                # agents_common.py inga irukku
from agents_common import run_agent  # noqa: E402
from mcp_bridge import connect, gemini_tools  # noqa: E402

SERVER = HERE.parent / "6.4.2-mcp-server" / "hotel_server.py"      # server next lesson-la explain; ippo use mattum

# python run_mcp_client.py "Is a deluxe room free on 2026-12-25, and what is the weather in Madurai?"
question = sys.argv[1] if len(sys.argv) > 1 else "Is a deluxe room free on 2026-12-25, and what is the weather in Madurai?"


async def main():
    async with connect(SERVER) as session:                       # server start + handshake
        declarations, functions = await gemini_tools(session)    # server tools -> Gemini tools
        print("Tools from server:", [d["name"] for d in declarations])
        print(f"Question: {question}")
        # run_agent sync; adhai thread-la odiduvom, appo event loop MCP-ku free-aa irukkum
        answer = await asyncio.to_thread(run_agent, question, declarations, functions)
        print("Answer:", answer)


asyncio.run(main())
