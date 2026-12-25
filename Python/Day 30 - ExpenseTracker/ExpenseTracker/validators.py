"""Input conversion and validation helpers."""
from datetime import date

def parse_amount(value: str) -> float:
    try:
        amount = float(value)
    except ValueError as exc:
        raise ValueError("Enter a valid number.") from exc
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount

def parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError("Use the date format YYYY-MM-DD.") from exc

def validate_non_empty(value: str, field_name: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} cannot be empty.")
    return cleaned

# TODO: Add validate_payment_method() and validate_date_range().
