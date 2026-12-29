import json

from dotenv import load_dotenv
from google import genai

# .env-la irukka GEMINI_API_KEY-a thaana edukkum
load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"


# namma app-oda function (inga fake data)
def check_rooms(room: str, date: str) -> dict:
    free = {("double", "2026-12-20"): 3}
    return {"room": room, "date": date, "free": free.get((room, date), 0)}


# model-ku tool-a vivarikkirom: peru, velai, arguments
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
    # model sonnadha namma check pannurom
    if name != "check_rooms":
        return {"error": f"unknown tool: {name}"}
    if args.get("room") not in ("single", "double") or not args.get("date"):
        return {"error": "invalid arguments"}
    return check_rooms(args["room"], args["date"])


interaction = client.interactions.create(
    model=MODEL,
    input="Is a double room free on 2026-12-20?",
    tools=[ROOM_TOOL],
)

# endless loop aagaama max 3 suthu
for _ in range(3):
    calls = [s for s in interaction.steps if s.type == "function_call"]
    if not calls:
        break  # tool venaam, final badhil vandhaachu

    results = []
    for call in calls:  # ore neram pala calls varalaam
        output = run_tool(call.name, call.arguments)
        print("Tool:", call.name, call.arguments, "->", output)
        results.append({
            "type": "function_result",
            "name": call.name,
            "call_id": call.id,  # endha call-ku badhil nu sollum
            "result": [{"type": "text", "text": json.dumps(output)}],
        })

    # result-a model-kitta thirumba anuppurom
    interaction = client.interactions.create(
        model=MODEL,
        previous_interaction_id=interaction.id,
        input=results,
        tools=[ROOM_TOOL],
    )

if interaction.status != "completed":
    raise RuntimeError(f"Badhil mudiyala: {interaction.status}")

print(interaction.output_text)