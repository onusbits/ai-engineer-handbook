import json
import logging
import time
from datetime import date

from hotel_assistant_ai.usage import log_usage

logger = logging.getLogger(__name__)

# dummy data: (room, date) -> kaali rooms
FREE_ROOMS = {("double", "2026-12-20"): 3, ("single", "2026-12-20"): 0}

# model-ku tool-a vivarikkirom
ROOM_TOOL = {
    "type": "function",
    "name": "check_rooms",
    "description": "Get the number of free hotel rooms for one date.",
    "parameters": {
        "type": "object",
        "properties": {
            "room": {"type": "string", "enum": ["single", "double"]},
            "date": {"type": "string", "description": "YYYY-MM-DD"},
        },
        "required": ["room", "date"],
    },
}


def run_tool(name: str, args: dict) -> dict:
    """Check the model's request before running anything."""
    if name != "check_rooms":  # allow list
        return {"error": f"unknown tool: {name}"}
    room, day = args.get("room"), args.get("date")
    if room not in ("single", "double"):
        return {"error": "room must be single or double"}
    try:
        date.fromisoformat(day)  # date format sariyaa
    except (TypeError, ValueError):
        return {"error": "date must be YYYY-MM-DD"}
    if (room, day) not in FREE_ROOMS:  # theriyalana "0" nu sollaadhe
        return {"error": "no data for that date"}
    return {"room": room, "date": day, "free": FREE_ROOMS[(room, day)]}


def ask_about_rooms(client, model: str, question: str, today: date) -> str:
    options = {
        "model": model,
        "tools": [ROOM_TOOL],
        "system_instruction": (
            f"You are a hotel assistant. Today is {today.isoformat()}. "
            "Use the tool for availability. Never invent numbers. "
            "You cannot make bookings."
        ),
    }

    def call_model(**request):  # ovvoru call-um log aagum
        start = time.perf_counter()
        reply = client.interactions.create(**request, **options)
        log_usage("rooms", model, getattr(reply, "usage", None), start)
        return reply

    reply = call_model(input=question)

    for _ in range(3):  # endless loop thadukka
        calls = [s for s in reply.steps if s.type == "function_call"]
        if not calls:
            break
        results = []
        for call in calls:
            output = run_tool(call.name, call.arguments)
            logger.info("tool %s %s -> %s", call.name, call.arguments, output)
            results.append({
                "type": "function_result",
                "name": call.name,
                "call_id": call.id,  # endha call-oda badhil
                "result": [{"type": "text", "text": json.dumps(output)}],
            })
        # result-a model-kitta thirumba anuppu
        reply = call_model(input=results, previous_interaction_id=reply.id)

    if reply.status != "completed":
        raise RuntimeError(f"Reply not completed: {reply.status}")
    return reply.output_text