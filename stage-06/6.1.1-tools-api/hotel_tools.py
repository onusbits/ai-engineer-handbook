"""Hotel tools: Python functions + the declarations Gemini reads.

Later stage06 lessons (memory, reasoning, MCP) reuse this file.
"""
import json
import urllib.parse
import urllib.request

# Hotel city coordinates (weather API-ku venum)
CITIES = {"chennai": (13.08, 80.27), "madurai": (9.93, 78.12)}

# Fake booking-system data. Real project-la idhu hotel-oda booking API.
ROOMS = {
    "2026-12-24": {"standard": {"left": 3, "price": 3500}, "deluxe": {"left": 0, "price": 6500}, "family": {"left": 1, "price": 8000}},
    "2026-12-25": {"standard": {"left": 5, "price": 3500}, "deluxe": {"left": 2, "price": 6500}, "family": {"left": 2, "price": 8000}},
}


def check_room_availability(date, room_type):
    # Hotel booking system-a kekkura tool (ippo fake data)
    day = ROOMS.get(date)
    if day is None:
        return {"error": f"no data for {date}"}
    room = day.get(room_type)
    if room is None:
        return {"error": f"unknown room type: {room_type}"}
    return {"date": date, "room_type": room_type, "rooms_left": room["left"], "price_inr": room["price"]}


def get_weather(city):
    # Nijamaana public API (Open-Meteo, key venaam)
    coords = CITIES.get(city.lower())
    if coords is None:
        return {"error": f"city not supported: {city}"}
    query = urllib.parse.urlencode({"latitude": coords[0], "longitude": coords[1], "current": "temperature_2m,precipitation"})
    with urllib.request.urlopen(f"https://api.open-meteo.com/v1/forecast?{query}", timeout=10) as response:
        current = json.load(response)["current"]
    return {"city": city, "temperature_c": current["temperature_2m"], "rain_mm": current["precipitation"]}


# Model indha declarations-a mattum paarkkum: name, description, parameters
DECLARATIONS = [
    {
        "type": "function",
        "name": "check_room_availability",
        "description": "Check how many rooms are left and the price for a room type on a date.",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {"type": "string", "description": "Date as YYYY-MM-DD, for example 2026-12-24"},
                "room_type": {"type": "string", "enum": ["standard", "deluxe", "family"]},
            },
            "required": ["date", "room_type"],
        },
    },
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get the current temperature and rain for a hotel city.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string", "description": "City name, for example Chennai"}},
            "required": ["city"],
        },
    },
]

# Tool name -> real Python function (model sonna name-a code-la kandupidikka)
FUNCTIONS = {
    "check_room_availability": check_room_availability,
    "get_weather": get_weather,
}
