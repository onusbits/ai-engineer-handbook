"""MCP client bridge: MCP server-oda tools-a Gemini declarations-a maathum, call-a server-ku anuppum.

Next MCP lessons (17 to 21) idhai thaan use pannum.
"""
import asyncio
import json
import sys
from contextlib import asynccontextmanager

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


@asynccontextmanager
async def connect(server_path, env=None):
    # step 1: server-a subprocess-aa start panni, stdin/stdout vazhiyaa pesum
    params = StdioServerParameters(command=sys.executable, args=[str(server_path)], env=env)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()                 # handshake: version, capabilities
            yield session


def _clean(schema):
    # Gemini-ku theva illaadha "title" key-a neekkurom
    return {k: _clean(v) if isinstance(v, dict) else v for k, v in schema.items() if k != "title"}


def _make_caller(session, loop, name):
    def call(**args):
        # run_agent normal (sync) function; MCP async. Adhunaala event loop-ku call anuppi wait pannrom.
        result = asyncio.run_coroutine_threadsafe(session.call_tool(name, args), loop).result()
        if result.is_error:
            return {"error": result.content[0].text}
        if result.structured_content:
            return result.structured_content
        text = result.content[0].text            # mcp 2.x: dict result JSON text-aa varum
        try:
            return json.loads(text)
        except ValueError:
            return {"text": text}
    return call


async def gemini_tools(session):
    # step 2: server-kitta "enna tools irukku?" nu kelu -> Gemini declarations + functions
    loop = asyncio.get_running_loop()
    listed = await session.list_tools()
    declarations, functions = [], {}
    for tool in listed.tools:
        declarations.append({
            "type": "function",
            "name": tool.name,
            "description": tool.description or "",
            "parameters": _clean(tool.input_schema),
        })
        functions[tool.name] = _make_caller(session, loop, tool.name)
    return declarations, functions
