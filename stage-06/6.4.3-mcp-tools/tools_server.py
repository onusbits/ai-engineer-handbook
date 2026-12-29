"""MCP tools nalla design: Literal enum, Field description, read-only hint, write tool, clear errors."""
import sys
from pathlib import Path
from typing import Literal

from mcp.server.mcpserver import MCPServer   # mcp 2.x: FastMCP-nu peru maaritchu
from mcp.types import ToolAnnotations
from pydantic import Field

sys.path.append(str(Path(__file__).resolve().parent.parent / "6.1.1-tools-api"))   # hotel_tools.py inga irukku
from hotel_tools import ROOMS, check_room_availability  # noqa: E402

mcp = MCPServer("hotel-tools")


# READ tool: readOnlyHint = "idhu data maathaadhu" nu client-ku sollum (approval kekka venaam)
@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def check_room(
    date: str = Field(description="Date as YYYY-MM-DD, for example 2026-12-24"),
    room_type: Literal["standard", "deluxe", "family"] = Field(description="Room category"),
) -> dict:
    """Check how many rooms are left and the price for a date."""
    return check_room_availability(date, room_type)


# WRITE tool: data maathum, adhunaala readOnlyHint illa. Thappaa irundhaa exception -> isError=True
@mcp.tool()
def book_room(
    date: str = Field(description="Date as YYYY-MM-DD"),
    room_type: Literal["standard", "deluxe", "family"] = Field(description="Room category"),
) -> dict:
    """Book one room. Fails if no room is left."""
    room = ROOMS.get(date, {}).get(room_type)
    if room is None:
        raise ValueError(f"no data for {date} / {room_type}")
    if room["left"] <= 0:
        raise ValueError(f"{room_type} rooms are sold out on {date}")
    room["left"] -= 1                      # fake booking system-la oru room kuraikkum
    return {"booked": room_type, "date": date, "rooms_left": room["left"]}


if __name__ == "__main__":
    mcp.run()
