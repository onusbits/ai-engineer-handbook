import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_cli  # noqa: E402
from web_tools import DECLARATIONS, FUNCTIONS  # noqa: E402

run_cli("Open https://example.com and tell me in one sentence what the page says.", DECLARATIONS, FUNCTIONS)
