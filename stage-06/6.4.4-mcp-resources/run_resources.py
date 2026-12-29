import asyncio
import sys
from pathlib import Path

from pydantic import AnyUrl

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))                       # agents_common.py inga irukku
sys.path.append(str(HERE.parent / "6.4.1-mcp-client"))     # mcp_bridge.py inga irukku
from agents_common import ask  # noqa: E402
from mcp_bridge import connect  # noqa: E402

# python run_resources.py "What time is checkout and is breakfast included?"
question = sys.argv[1] if len(sys.argv) > 1 else "What time is checkout and what is on the breakfast menu?"


async def main():
    async with connect(HERE / "resources_server.py") as session:
        # step 1: enna resources irukku? (fixed URI + template)
        fixed = await session.list_resources()
        templates = await session.list_resource_templates()
        print("Resources:", [str(r.uri) for r in fixed.resources])
        print("Templates:", [t.uri_template for t in templates.resource_templates])

        # step 2: app-lae resource-a padikkum (model tool call panna vendaam)
        texts = []
        for name in ("checkout_policy", "breakfast_menu"):
            result = await session.read_resource(AnyUrl(f"hotel://docs/{name}"))
            texts.append(result.contents[0].text)
        context = "\n".join(texts)
        print("\nResource text:\n" + context)

        # step 3: andha text-a context-aa kuduthu model-a ketkirom
        print("\nAnswer:", ask(f"Answer using only this context.\nContext:\n{context}\nQuestion: {question}"))


asyncio.run(main())
