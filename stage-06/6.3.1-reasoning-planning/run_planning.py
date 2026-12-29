import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.append(str(HERE))                       # agents_common.py inga irukku
sys.path.append(str(HERE / "6.1.1-tools-api"))      # hotel_tools.py inga irukku
from agents_common import ask, run_agent  # noqa: E402
from hotel_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

# python run_planning.py "A couple wants a deluxe room on 2026-12-25 in Madurai. Check room and weather, then advise."
goal = sys.argv[1] if len(sys.argv) > 1 else (
    "A family of 4 wants to stay on 2026-12-25 in Chennai. Check which room type has space, "
    "its price and the weather, then recommend one."
)

# step 1: tools use pannaama, mudhalla PLAN mattum ezhudha sollrom
plan = ask(
    "You have two tools: check_room_availability(date, room_type) and get_weather(city).\n"
    "Write a short numbered plan (max 4 steps). Do not answer yet.\n"
    f"Request: {goal}"
)
print("Plan:\n" + plan + "\n")

# step 2: andha plan-a follow panni, tools use panni answer ezhudhum
print("Answer:", run_agent(f"Request: {goal}\nFollow this plan step by step, using the tools:\n{plan}", DECLARATIONS, FUNCTIONS))
