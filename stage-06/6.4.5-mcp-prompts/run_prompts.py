import asyncio
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))                       # agents_common.py inga irukku
sys.path.append(str(HERE.parent / "6.4.1-mcp-client"))     # mcp_bridge.py inga irukku
from agents_common import ask  # noqa: E402
from mcp_bridge import connect  # noqa: E402

# python run_prompts.py "Ravi" "The Wi-Fi was not working in my room."
guest = sys.argv[1] if len(sys.argv) > 1 else "Ravi"
complaint = sys.argv[2] if len(sys.argv) > 2 else "The Wi-Fi was not working in my room."


async def main():
    async with connect(HERE / "prompts_server.py") as session:
        # step 1: server-la enna prompts irukku?
        listed = await session.list_prompts()
        for p in listed.prompts:
            print(f"Prompt: {p.name} | args: {[a.name for a in (p.arguments or [])]}")

        # step 2: oru prompt-a arguments-oda vaangu; server template-a fill pannum
        result = await session.get_prompt("complaint_reply", {"guest_name": guest, "complaint": complaint})
        prompt_text = result.messages[0].content.text
        print("\nPrompt from server:\n" + prompt_text)

        # step 3: andha prompt-a model-ku anuppu
        print("\nModel reply:", ask(prompt_text))


asyncio.run(main())
