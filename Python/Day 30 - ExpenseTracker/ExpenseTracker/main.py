"""Application entry point for the Expense Tracker."""
import logging
from config import LOG_FILE
from cli import run_menu
from storage import load_expenses

def configure_logging() -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
    )

def main() -> None:
    configure_logging()
    try:
        expenses = load_expenses()
        run_menu(expenses)
    except Exception:
        logging.exception("Application could not start.")
        print("The application could not start. Check the log file for details.")

if __name__ == "__main__":
    main()
