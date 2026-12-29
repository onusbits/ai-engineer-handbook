"""MCP access control (demo): token -> role. Guest oru tool mattum; staff ellaame.

Real remote server-la token OAuth 2.1 / secrets manager-la irundhu varum. Inga env variable use pannrom.
"""
import os

from mcp.server.mcpserver import MCPServer   # mcp 2.x: FastMCP-nu peru maaritchu

# DEMO MATTUM: real project-la token-a code-la ezhudhaadheenga (secrets manager use pannunga)
TOKENS = {"guest-123": "guest", "staff-456": "staff"}
ROLE = TOKENS.get(os.environ.get("HOTEL_TOKEN", ""))         # client start-la anuppina token-a server padikkum

BOOKINGS = {"G-101": "deluxe, 2026-12-25", "G-102": "family, 2026-12-24"}

mcp = MCPServer("hotel-secure")


def require(role):
    # step 1: yaar nu theriyalaya -> 401. Theriyum aana permission illa -> 403.
    if ROLE is None:
        raise PermissionError("401: missing or invalid token")
    if role == "staff" and ROLE != "staff":
        raise PermissionError("403: staff only")


@mcp.tool()
def hotel_info() -> dict:
    """Public hotel info. Any valid token can use it."""
    require("guest")
    return {"name": "Sunrise Hotel", "checkout": "11:00"}


@mcp.tool()
def list_bookings() -> dict:
    """All guest bookings. Staff only (private data)."""
    require("staff")                                         # least privilege: guest-ku idhu kidaiyaadhu
    return BOOKINGS


if __name__ == "__main__":
    mcp.run()
