"""7.1.1 State, part A: API-free demo (Gemini venaam, ethanai thadava venaalum run pannalaam).

Idea: State = ellaa node-um share panra ONE dictionary.
Each node full state-a maathaadhu; thanoda partial update-a mattum return pannum.
"""
import operator
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    guest: str
    nights: int                                   # normal field: pudhu value pazhaiyadha overwrite pannum
    log: Annotated[list[str], operator.add]       # reducer: pudhu value pazhaiyadhoda ADD aagum


def pick_nights(state: State) -> dict:
    # Partial update: nights + log mattum return. guest-a thodala.
    return {"nights": 2, "log": ["pick_nights: nights = 2"]}


def add_extra_night(state: State) -> dict:
    # Previous node set pannina state.nights inga padikkalaam
    return {"nights": state["nights"] + 1, "log": ["add_extra_night: nights = 3"]}


# Graph build: node register -> edge (order) -> compile
builder = StateGraph(State)
builder.add_node("pick_nights", pick_nights)
builder.add_node("add_extra_night", add_extra_night)
builder.add_edge(START, "pick_nights")
builder.add_edge("pick_nights", "add_extra_night")
builder.add_edge("add_extra_night", END)
graph = builder.compile()

# Initial state kodukkanum: log-ku empty list (reducer andha list-oda add pannum)
final = graph.invoke({"guest": "Ravi", "nights": 0, "log": []})

print("Final state:", final)
print("Log:")
for line in final["log"]:
    print("  -", line)

# Each invoke = pudhu state. Pazhaiya run-oda data next run-ku varaadhu.
again = graph.invoke({"guest": "Meena", "nights": 0, "log": []})
print("Second run (fresh state):", again["guest"], again["nights"], len(again["log"]))
