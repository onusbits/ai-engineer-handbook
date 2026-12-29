import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_cli  # noqa: E402
from calc_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

run_cli(
    "A guest stays 3 nights in a deluxe room at 6500 INR per night plus 18 percent GST. What is the total bill?",
    DECLARATIONS,
    FUNCTIONS,
)
