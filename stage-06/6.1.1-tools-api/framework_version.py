"""6.1.1 framework version: same hotel tools, now run by LangChain/LangGraph.

Compare with call_tools.py (own loop). Here the framework runs the loop.
"""
import os
import sys

from dotenv import load_dotenv
from langchain.agents import create_agent            # LangGraph-la run aagum agent
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

import hotel_tools                                    # same folder; same tool logic

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")


# Framework-ku tool name + docstring venum; docstring thaan model-ku description
@tool
def check_room_availability(date: str, room_type: str) -> dict:
    """Check how many rooms are left and the price. date is YYYY-MM-DD; room_type is standard, deluxe or family."""
    return hotel_tools.check_room_availability(date, room_type)


@tool
def get_weather(city: str) -> dict:
    """Get the current temperature and rain for a hotel city, for example Chennai."""
    return hotel_tools.get_weather(city)


model = ChatGoogleGenerativeAI(model="gemini-3.8-flash", google_api_key=API_KEY, max_retries=1)  # 429-ku hang aagaama
agent = create_agent(model, tools=[check_room_availability, get_weather])

question = sys.argv[1] if len(sys.argv) > 1 else (
    "Is a deluxe room free on 2026-12-24, and what is the weather in Chennai right now?"
)

# Loop-a framework paarthukkum; naama oru thadava invoke pannaa podhum
result = agent.invoke({"messages": [{"role": "user", "content": question}]})

for message in result["messages"]:
    for call in getattr(message, "tool_calls", None) or []:
        print(f"Tool call: {call['name']}({call['args']})")

print("Answer:", result["messages"][-1].text)
