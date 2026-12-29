import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_cli  # noqa: E402
from hotel_search import DECLARATIONS, FUNCTIONS  # noqa: E402

run_cli("What time is breakfast, and can I bring my dog?", DECLARATIONS, FUNCTIONS)
