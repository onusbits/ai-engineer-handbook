import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_agent  # noqa: E402
from hotel_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

question = sys.argv[1] if len(sys.argv) > 1 else (
    "Is a deluxe room free on 2026-12-24, and what is the weather in Chennai right now?"
)

print(f"Question: {question}")
print("Answer:", run_agent(question, DECLARATIONS, FUNCTIONS))
