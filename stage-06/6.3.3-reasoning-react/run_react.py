import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.append(str(HERE))                       # agents_common.py inga irukku
sys.path.append(str(HERE / "6.1.1-tools-api"))      # hotel_tools.py inga irukku
from agents_common import ask, call_tool  # noqa: E402
from hotel_tools import FUNCTIONS  # noqa: E402

# python run_react.py "Is a family room free on 2026-12-25, and should the guest carry an umbrella in Chennai?"
question = sys.argv[1] if len(sys.argv) > 1 else "Is a family room free on 2026-12-25, and should the guest carry an umbrella in Chennai?"

# ReAct: model "Thought -> Action -> Observation" format-la yosikkum. Namma Observation-a code-lae kodukkrom.
INSTRUCTIONS = """Answer the question using this exact format, one step at a time:
Thought: what you think and what you need next
Action: tool_name{"arg": "value"}
Stop after the Action line and wait for the Observation.
When you have enough information, write:
Thought: I can answer now
Final Answer: the answer for the guest
Tools: check_room_availability{"date": "YYYY-MM-DD", "room_type": "standard|deluxe|family"} ; get_weather{"city": "Chennai"}
"""

transcript = f"{INSTRUCTIONS}\nQuestion: {question}\n"

for step in range(1, 6):                                    # max 5 step: endless loop varaadhu
    reply = ask(transcript)
    reply = reply.split("Observation:")[0].strip()          # model thaane Observation ezhudhina adhai vettidu
    print(f"--- Step {step} ---\n{reply}")
    transcript += reply + "\n"

    if "Final Answer:" in reply:                            # mudivu kidaichuchu
        break

    match = re.search(r"Action:\s*(\w+)\s*(\{.*?\})", reply, re.S)
    if not match:
        print("No action found, stopping.")
        break
    try:
        args = json.loads(match.group(2))
        observation = call_tool(FUNCTIONS, match.group(1), args)   # code-lae tool nadathum
    except json.JSONDecodeError:
        observation = {"error": "action arguments must be valid JSON"}
    print(f"Observation: {observation}")
    transcript += f"Observation: {observation}\n"           # result-a thirumba model-ku
