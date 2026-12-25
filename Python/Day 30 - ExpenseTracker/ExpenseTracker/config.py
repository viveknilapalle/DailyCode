"""Central location for application paths."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
EXPORT_DIR = BASE_DIR / "exports"
LOG_DIR = BASE_DIR / "logs"

DATA_FILE = DATA_DIR / "expenses.json"
LOG_FILE = LOG_DIR / "expense_tracker.log"
