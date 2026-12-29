"""6.2.1 framework version: LangGraph checkpointer = short-term memory.

chat_window.py-la history list-a naamae maintain pannom; inga thread_id vechu framework paarthukkum.
"""
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

QUESTIONS = [
    "Hi, my name is Ravi and I want a deluxe room.",
    "What is my name?",
    "Which room type did I ask for?",
]

model = ChatGoogleGenerativeAI(model="gemini-3.8-flash", google_api_key=API_KEY, max_retries=1)
agent = create_agent(
    model,
    tools=[],
    system_prompt="You are a hotel assistant. Answer in one short sentence.",
    checkpointer=InMemorySaver(),      # chat history-a thread_id-ku pinnaadi save pannum
)

config = {"configurable": {"thread_id": "guest-1"}}   # same thread_id = same conversation
for question in QUESTIONS:
    result = agent.invoke({"messages": [{"role": "user", "content": question}]}, config)
    print(f"Guest: {question}\nAssistant: {result['messages'][-1].text}\n")
