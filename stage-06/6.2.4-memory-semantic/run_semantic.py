import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_cli  # noqa: E402
from semantic_facts import DECLARATIONS, FUNCTIONS  # noqa: E402

# "puppy" nu fact-la illa; "pets" fact meaning-vechu match aaganum
run_cli("Can I bring my puppy with me?", DECLARATIONS, FUNCTIONS)
