"""MCP prompts: server-la irukkura reusable prompt templates. User select pannuvaanga (model alla)."""
from mcp.server.mcpserver import MCPServer   # mcp 2.x: FastMCP-nu peru maaritchu

mcp = MCPServer("hotel-prompts")


# Arguments = type-hinted parameters; return text = model-ku pogum prompt
@mcp.prompt()
def complaint_reply(guest_name: str, complaint: str) -> str:
    """Write a polite reply to a guest complaint."""
    return (
        f"You are the guest relations manager of a hotel. Write a reply to {guest_name}.\n"
        f"Complaint: {complaint}\n"
        "Rules: say sorry once, offer exactly one clear action, under 60 words."
    )


@mcp.prompt()
def checkin_summary(room_type: str) -> str:
    """Summarise what a guest should know at check-in."""
    return f"Write 3 short bullet points a front-desk agent should tell a guest checking into a {room_type} room."


if __name__ == "__main__":
    mcp.run()
