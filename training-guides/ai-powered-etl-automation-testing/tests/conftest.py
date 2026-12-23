import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1] / "labs"
sys.path.insert(0, str(LABS))
