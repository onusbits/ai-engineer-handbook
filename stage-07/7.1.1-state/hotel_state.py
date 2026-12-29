"""7.1.1 State, part B: Hotel booking graph with shared state (Gemini use pannum, 2 calls per run).

Flow: understand (LLM) -> check_room (plain code) -> write_reply (LLM)
State carries the data from one node to the next.
"""
import operator
import sys
from pathlib import Path
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph

sys.path.append(str(Path(__file__).resolve().parent.parent))   # orch_common.py inga irukku
from orch_common import ask  # noqa: E402

# Demo hotel data: room type -> (available?, price per night)
ROOMS = {"standard": (True, 2500), "deluxe": (False, 4500), "suite": (True, 9000)}


class BookingState(TypedDict):
    request: str                                  # guest sonna original message
    room_type: str                                # understand node fill pannum
    available: bool                               # check_room node fill pannum
    price: int                                    # check_room node fill pannum
    reply: str                                    # write_reply node fill pannum
    log: Annotated[list[str], operator.add]       # ovvoru node-um oru line add pannum


def understand(state: BookingState) -> dict:
    # Gemini call 1: free text-la irundhu room type eduthuko
    answer = ask(
        "Which room type does the guest want? Reply with ONE word only: "
        "standard, deluxe or suite.\n"
        f"Guest: {state['request']}"
    ).lower()
    room_type = answer if answer in ROOMS else "standard"      # model thappa sonnaalum crash aagaadhu
    return {"room_type": room_type, "log": [f"understand -> {room_type}"]}


def check_room(state: BookingState) -> dict:
    # Plain code: LLM venaam. Previous node-oda room_type-a state-la irundhu padikkirom
    available, price = ROOMS[state["room_type"]]
    return {"available": available, "price": price, "log": [f"check_room -> available={available}"]}


def write_reply(state: BookingState) -> dict:
    # Gemini call 2: state-la irukka facts-a vechu reply ezhudhu
    reply = ask(
        "You are a hotel assistant. Reply to the guest in 2 short sentences.\n"
        f"Guest asked: {state['request']}\n"
        f"Room: {state['room_type']}, available: {state['available']}, price per night: Rs {state['price']}.\n"
        "If not available, say sorry and suggest a different room type."
    )
    return {"reply": reply, "log": ["write_reply -> done"]}


def build_graph():
    builder = StateGraph(BookingState)
    builder.add_node("understand", understand)
    builder.add_node("check_room", check_room)
    builder.add_node("write_reply", write_reply)
    builder.add_edge(START, "understand")
    builder.add_edge("understand", "check_room")
    builder.add_edge("check_room", "write_reply")
    builder.add_edge("write_reply", END)
    return builder.compile()
