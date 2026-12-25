"""Terminal menu and user interaction."""
import logging
from datetime import date
from models import Expense, ALLOWED_PAYMENT_METHODS
from config import DATA_FILE
from storage import save_expenses
from services import (
    add_expense, next_expense_id, sort_expenses,
    find_expense, filter_by_category,
)
from reports import calculate_total, category_totals
from validators import parse_amount, parse_date, validate_non_empty

def display_menu() -> None:
    print("\n" + "=" * 38)
    print("          EXPENSE TRACKER")
    print("=" * 38)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense")
    print("4. Filter by Category")
    print("5. View Spending Summary")
    print("0. Exit")

def handle_add_expense(expenses: list[Expense]) -> None:
    try:
        title = validate_non_empty(input("Expense title: "), "Title")
        amount = parse_amount(input("Amount: "))
        category = validate_non_empty(input("Category: "), "Category")
        expense_date = parse_date(input("Date (YYYY-MM-DD): "))
        print("Payment methods:", ", ".join(sorted(ALLOWED_PAYMENT_METHODS)))
        payment_method = validate_non_empty(input("Payment method: "), "Payment method")
        if payment_method not in ALLOWED_PAYMENT_METHODS:
            raise ValueError("Choose one of the listed payment methods.")

        expense = Expense(
            next_expense_id(expenses), title, amount, category,
            expense_date, payment_method,
        )
        updated = add_expense(expenses, expense)
        save_expenses(updated)
        expenses.append(expense)
        logging.info("Added expense ID %s", expense.expense_id)
        print("Expense added successfully.")
    except ValueError as exc:
        print(f"Invalid input: {exc}")

def handle_view_expenses(expenses: list[Expense]) -> None:
    if not expenses:
        print("No expenses recorded yet.")
        return
    for item in sort_expenses(expenses):
        print(
            f"ID: {item.expense_id} | {item.expense_date} | "
            f"{item.title} | {item.category} | ₹{item.amount:.2f} | "
            f"{item.payment_method}"
        )

def handle_search(expenses: list[Expense]) -> None:
    try:
        expense_id = int(input("Expense ID: "))
        item = find_expense(expenses, expense_id)
        print(item if item else "Expense not found.")
    except ValueError:
        print("Enter a valid numeric ID.")

def handle_category_filter(expenses: list[Expense]) -> None:
    category = input("Category: ").strip()
    matches = filter_by_category(expenses, category)
    handle_view_expenses(matches)

def handle_summary(expenses: list[Expense]) -> None:
    print(f"Total spending: ₹{calculate_total(expenses):.2f}")
    for category, total in category_totals(expenses).items():
        print(f"{category}: ₹{total:.2f}")

def run_menu(expenses: list[Expense]) -> None:
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            handle_add_expense(expenses)
        elif choice == "2":
            handle_view_expenses(expenses)
        elif choice == "3":
            handle_search(expenses)
        elif choice == "4":
            handle_category_filter(expenses)
        elif choice == "5":
            handle_summary(expenses)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
