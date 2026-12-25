"""Pure reporting functions: calculate and return values."""
from models import Expense

def calculate_total(expenses: list[Expense]) -> float:
    return sum(item.amount for item in expenses)

def category_totals(expenses: list[Expense]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for item in expenses:
        totals[item.category] = totals.get(item.category, 0.0) + item.amount
    return totals

# TODO: Implement monthly_totals() using (year, month) as the dictionary key.
# TODO: Consider average expense and highest-value expense.
