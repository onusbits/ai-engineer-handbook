import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_agent  # noqa: E402
from hotel_db import DECLARATIONS, FUNCTIONS, seed  # noqa: E402

seed()                                                          # hotel.db illana create aagum

question = sys.argv[1] if len(sys.argv) > 1 else (
    "Find free deluxe rooms under 7000 rupees. Also check booking HB-1002 for guest Iyer."
)

print(f"Question: {question}")
print("Answer:", run_agent(question, DECLARATIONS, FUNCTIONS))
