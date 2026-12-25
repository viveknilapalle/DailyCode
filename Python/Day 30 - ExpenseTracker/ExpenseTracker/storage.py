"""JSON persistence: convert expenses to/from dictionaries."""
import json
from datetime import date
from pathlib import Path
from models import Expense
from config import DATA_FILE

def expense_to_dict(expense: Expense) -> dict:
    return {
        "expense_id": expense.expense_id,
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "expense_date": expense.expense_date.isoformat(),
        "payment_method": expense.payment_method,
    }

def dict_to_expense(data: dict) -> Expense:
    # Expense.__post_init__ validates the reconstructed record.
    return Expense(
        expense_id=int(data["expense_id"]),
        title=str(data["title"]),
        amount=float(data["amount"]),
        category=str(data["category"]),
        expense_date=date.fromisoformat(str(data["expense_date"])),
        payment_method=str(data["payment_method"]),
    )

def load_expenses(file_path: Path = DATA_FILE) -> list[Expense]:
    """Missing file means first run; malformed data raises an error."""
    if not file_path.exists():
        return []
    try:
        raw_data = json.loads(file_path.read_text(encoding="utf-8"))
        if not isinstance(raw_data, list):
            raise ValueError("Expense data must be a JSON list.")
        return [dict_to_expense(item) for item in raw_data]
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"Could not read expense data: {exc}") from exc

def save_expenses(expenses: list[Expense], file_path: Path = DATA_FILE) -> None:
    """Save through a temporary file to reduce partial-write risk."""
    file_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = file_path.with_suffix(file_path.suffix + ".tmp")
    payload = [expense_to_dict(item) for item in expenses]
    temporary_path.write_text(
        json.dumps(payload, indent=4), encoding="utf-8"
    )
    temporary_path.replace(file_path)
