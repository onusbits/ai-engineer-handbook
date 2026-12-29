"""Hotel MCP server: namma hotel tools-a MCP vazhiyaa expose pannum. Edhavadhu MCP client idhai use pannalaam."""
import sys
from pathlib import Path

from mcp.server.mcpserver import MCPServer   # mcp 2.x: FastMCP-nu peru maaritchu

sys.path.append(str(Path(__file__).resolve().parent.parent / "6.1.1-tools-api"))   # hotel_tools.py inga irukku
from hotel_tools import check_room_availability, get_weather  # noqa: E402

mcp = MCPServer("hotel")        # server peru


# Function name = tool name; type hints = input schema; docstring = description (model idhai paarkkum)
@mcp.tool()
def check_room(date: str, room_type: str) -> dict:
    """Check how many rooms are left and the price. date is YYYY-MM-DD; room_type is standard, deluxe or family."""
    return check_room_availability(date, room_type)


@mcp.tool()
def weather(city: str) -> dict:
    """Get the current temperature and rain for a hotel city (Chennai or Madurai)."""
    return get_weather(city)


if __name__ == "__main__":
    # stdio transport: client idhai subprocess-aa start pannum. IMPORTANT: print() podaadheenga;
    # stdout-thaan protocol channel, print panna message udaiyum.
    mcp.run()
