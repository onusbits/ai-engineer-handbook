"""7.1.1 State: run file. State ovvoru step-laum eppadi maarudhu-nu paakkalaam.

Run (lab root-la irundhu):
    uv run stage-07/7.1.1-state/run_state.py
    uv run stage-07/7.1.1-state/run_state.py "I want a suite for 2 nights"
"""
import sys

from hotel_state import build_graph

request = sys.argv[1] if len(sys.argv) > 1 else "Hi, we are a family and want a deluxe room on 25 December."
graph = build_graph()

# step 1: initial state. Empty fields-a ippo fill pannala, node-gal pannum.
initial = {"request": request, "room_type": "", "available": False, "price": 0, "reply": "", "log": []}
print("Initial state:", initial, "\n")

# step 2: oru run-la rendu view: "updates" = node maathinadhu mattum, "values" = full state
# (graph-a thirumba invoke pannaadheenga, adhu Gemini calls-a rendu madangu aakkum)
final = initial
for mode, chunk in graph.stream(initial, stream_mode=["updates", "values"]):
    if mode == "updates":
        for node_name, update in chunk.items():
            print(f"[{node_name}] updated:", update)
    else:
        final = chunk                  # kadaisiya "values" chunk = final state

# step 3: final state-la irundhu reply + log
print("\nFinal reply:", final["reply"])
print("Log:", final["log"])
