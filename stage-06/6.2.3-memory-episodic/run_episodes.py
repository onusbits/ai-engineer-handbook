import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_cli  # noqa: E402
from episode_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

# python run_episodes.py "Log this case: guest said the TV remote was missing; we sent a new one; guest was happy."
run_cli("A guest in room 201 says the AC is noisy. What did we do in similar past cases?", DECLARATIONS, FUNCTIONS)
