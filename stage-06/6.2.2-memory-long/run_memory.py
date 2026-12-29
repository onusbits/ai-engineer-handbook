import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_agent  # noqa: E402
from memory_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

RULES = (
    "You are a hotel assistant with memory tools. Save lasting guest preferences with save_memory. "
    "Before suggesting anything, call recall_memories.\nGuest says: "
)

# Run 1 (default): preference solluvom. Run 2: vera question; memory-lerndhu answer varanum.
#   uv run stage-06/6.2.2-memory-long/run_memory.py "Which room would you suggest for me?"
question = sys.argv[1] if len(sys.argv) > 1 else "Please remember that I like quiet rooms on a high floor."
print(f"Question: {question}")
print("Answer:", run_agent(RULES + question, DECLARATIONS, FUNCTIONS))
