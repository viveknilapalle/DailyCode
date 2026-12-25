"""Business logic. Keep input() and print() out of this module."""
from models import Expense
from datetime import date

def next_expense_id(expenses: list[Expense]) -> int:
    return max((item.expense_id for item in expenses), default=0) + 1

def add_expense(expenses: list[Expense], expense: Expense) -> list[Expense]:
    if any(item.expense_id == expense.expense_id for item in expenses):
        raise ValueError("An expense with this ID already exists.")
    return [*expenses, expense]

def find_expense(expenses: list[Expense], expense_id: int) -> Expense | None:
    for item in expenses:
        if item.expense_id == expense_id:
            return item
    return None

def sort_expenses(expenses: list[Expense]) -> list[Expense]:
    return sorted(
        expenses,
        key=lambda item: (item.expense_date, item.expense_id),
        reverse=True,
    )

def filter_by_category(expenses: list[Expense], category: str) -> list[Expense]:
    wanted = category.strip().casefold()
    return [item for item in expenses if item.category.casefold() == wanted]

def filter_by_date_range(
    expenses: list[Expense], start_date: date, end_date: date
) -> list[Expense]:
    if start_date > end_date:
        raise ValueError("Start date cannot be after end date.")
    return [
        item for item in expenses
        if start_date <= item.expense_date <= end_date
    ]

# TODO 1: Implement update_expense() without changing the expense ID.
# TODO 2: Implement delete_expense() and raise ValueError if ID is missing.
