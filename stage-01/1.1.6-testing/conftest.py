# Lets pytest find cart.py in this folder, whatever folder you run from
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
