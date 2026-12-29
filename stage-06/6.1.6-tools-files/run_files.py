import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_cli  # noqa: E402
from file_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

run_cli("What is the late check-out rule? Read the right document first.", DECLARATIONS, FUNCTIONS)
