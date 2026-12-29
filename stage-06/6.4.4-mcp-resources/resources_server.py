"""MCP resources: model "call" pannaadhu; app read pannum read-only data (documents)."""
from pathlib import Path

from mcp.server.mcpserver import MCPServer   # mcp 2.x: FastMCP-nu peru maaritchu

DOCS = Path(__file__).resolve().parent.parent / "6.1.6-tools-files" / "hotel_docs"    # lesson 6.1.6-la ezhudhina docs

mcp = MCPServer("hotel-resources")


# Fixed URI resource: hotel://info/contact
@mcp.resource("hotel://info/contact")
def contact() -> str:
    """Front desk contact details."""
    return "Front desk: dial 0 from your room. Phone: +91 44 0000 0000. Open 24 hours."


# Template resource: hotel://docs/{name}; {name} URI-la irundhu function-ku varum
@mcp.resource("hotel://docs/{name}")
def doc(name: str) -> str:
    """Read a hotel document, for example checkout_policy or breakfast_menu."""
    path = DOCS / f"{Path(name).name}.txt"        # Path(name).name: "../" maathiri path-trick-a thadukkum
    if not path.exists():
        raise ValueError(f"unknown document: {name}")
    return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()
