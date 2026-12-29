import json


# namma app-oda unmaiyaana function (inga fake data)
def check_rooms(room: str, date: str) -> dict:
    free = {("double", "2026-12-20"): 3}
    return {"room": room, "date": date, "free": free.get((room, date), 0)}


# allow list: indha functions mattum dhaan run aagum
TOOLS = {"check_rooms": check_rooms}


def run_tool(name: str, args: dict) -> dict:
    if name not in TOOLS:
        return {"error": f"unknown tool: {name}"}
    if args.get("room") not in ("single", "double"):
        return {"error": "room must be single or double"}
    if not isinstance(args.get("date"), str):
        return {"error": "date is required"}
    return TOOLS[name](args["room"], args["date"])


# model anuppara request maari namma ezhudhinadhu
calls = [
    ("check_rooms", {"room": "double", "date": "2026-12-20"}),
    ("check_rooms", {"room": "suite", "date": "2026-12-20"}),
    ("delete_booking", {"id": "42"}),
]

for name, args in calls:
    print(name, "->", json.dumps(run_tool(name, args)))