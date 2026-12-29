import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.append(str(HERE))                       # agents_common.py inga irukku
sys.path.append(str(HERE / "6.1.1-tools-api"))      # hotel_tools.py inga irukku
from agents_common import ask, run_agent  # noqa: E402
from hotel_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

# python run_decompose.py "Prepare a welcome note for a family arriving in Chennai on 2026-12-24: room options with price and the weather."
task = sys.argv[1] if len(sys.argv) > 1 else (
    "Prepare a welcome note for a family arriving in Chennai on 2026-12-24: "
    "room options with price, and the weather."
)

# step 1: periya task-a 2-3 sinna sub-task aaga pirikka sollrom (JSON list)
raw = ask(
    "Split this task into exactly 2 small sub-tasks. Each must be answerable with the hotel tools "
    "(check_room_availability, get_weather) or plain writing. Return ONLY a JSON list of strings.\n"
    f"Task: {task}"
)
text = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()   # code fence irundha neekku
subtasks = json.loads(text)
print("Sub-tasks:", subtasks, "\n")

# step 2: ovvoru sub-task-um thani-thaniyaa solve (tools-oda)
results = []
for number, sub in enumerate(subtasks, start=1):
    answer = run_agent(sub, DECLARATIONS, FUNCTIONS)
    print(f"Sub-task {number}: {sub}\n  -> {answer}\n")
    results.append(f"{sub} -> {answer}")

# step 3: ellaa result-um serthu oru final answer
print("Final:", ask("Combine these results into one short, friendly note.\nTask: " + task + "\n" + "\n".join(results)))
