# Day 30 — Mini Project and Final Revision

## 1. Bringing Python Concepts Together

During the previous 29 days, you studied Python fundamentals, built-in data structures, functions, modules, file handling, object-oriented programming, type hints, iterators, generators, decorators, and testing.

The purpose of this final day is to apply those concepts together in a small but complete application.

A real application is not just a collection of statements. It usually has:
- A clear purpose and defined requirements.
- A way to receive and validate user input.
- Reusable functions and classes.
- A suitable way to organize code into modules.
- Persistent storage for information.
- Error handling.
- Tests that verify expected behavior.
- Documentation explaining how to use it.

This chapter uses a **Command-Line Expense Tracker** as the main mini project. You will design it in stages and use the final sections to revise the complete 30-day Python Foundations roadmap.

---

# Part A — Mini Project: Command-Line Expense Tracker

## 2. Project Overview

The Expense Tracker is a command-line application that allows a user to record and review personal expenses.

The application stores expense records so that information is available after the program closes.

### Main features

1. Add a new expense.
2. View all expenses.
3. Search for an expense by its ID.
4. Filter expenses by category.
5. Filter expenses by date range.
6. Update an existing expense.
7. Delete an expense.
8. Calculate total spending.
9. Display category-wise spending.
10. Export records to CSV.
11. Handle invalid input and missing files safely.

### Example interaction

```text
====================================
          EXPENSE TRACKER
====================================
1. Add Expense
2. View All Expenses
3. Search Expense
4. Filter by Category
5. Filter by Date Range
6. Update Expense
7. Delete Expense
8. View Spending Summary
9. Export to CSV
0. Exit

Enter your choice: 1

Expense title: Internet Bill
Amount: 799
Category: Utilities
Date (YYYY-MM-DD): 2026-12-08
Payment method: UPI

Expense added successfully.
```

The application should be simple to use, but its internal structure should be maintainable.

## 3. Define the Requirements Before Coding

A project becomes easier to implement when its expected behavior is written down first.

### 3.1 Functional requirements

| ID | Requirement | Expected behavior |
|---|---|---|
| FR-01 | Add expense | Save a valid expense record |
| FR-02 | View expenses | Display stored expenses |
| FR-03 | Search expense | Find a record using its ID |
| FR-04 | Filter by category | Display matching records |
| FR-05 | Filter by date | Display records within a date range |
| FR-06 | Update expense | Modify an existing record |
| FR-07 | Delete expense | Remove a selected record |
| FR-08 | Spending summary | Calculate total and category-wise spending |
| FR-09 | Export CSV | Save records in CSV format |
| FR-10 | Persistent storage | Retain records after program exit |

### 3.2 Validation requirements

The application should reject or handle:
- An empty expense title.
- An amount that is zero or negative.
- An invalid date.
- An empty category.
- An unsupported payment method.
- An expense ID that does not exist.
- A date range whose start is after its end.
- Invalid menu choices.
- Invalid or corrupted stored data.

### 3.3 Non-functional requirements

- **Usability:** Menu options and error messages should be understandable.
- **Maintainability:** Keep storage, business logic, and user interaction separate.
- **Reliability:** Handle expected errors without unexpectedly terminating the application.
- **Portability:** Use standard-library features so the project works across supported operating systems.
- **Testability:** Business logic should be testable without repeatedly entering menu input.

## 4. Choose the Project Technology

Use the Python standard library for the first version.

| Requirement | Python feature |
|---|---|
| Structured expense records | `dataclasses` |
| Type annotations | Type hints |
| Date handling | `datetime.date` |
| JSON persistence | `json` |
| CSV export | `csv` |
| File paths | `pathlib` |
| Error handling | Exceptions |
| Application logging | `logging` |
| Command-line arguments | `argparse` |
| Automated tests | `unittest` |
| Temporary test files | `tempfile` |

No database or external web service is required for this version. JSON is sufficient for a small local application.

## 5. Plan the Project Structure

Avoid placing every class, function, and menu operation in one large Python file.

```text
ExpenseTracker/
│
├── main.py
├── models.py
├── storage.py
├── services.py
├── reports.py
├── validators.py
├── cli.py
├── config.py
├── requirements.txt
│
├── data/
│   └── expenses.json
│
├── exports/
│
├── logs/
│   └── expense_tracker.log
│
└── tests/
    ├── test_models.py
    ├── test_storage.py
    ├── test_services.py
    ├── test_reports.py
    └── test_validators.py
```

### Responsibility of each file

| File | Responsibility |
|---|---|
| `main.py` | Application entry point |
| `models.py` | Expense dataclass and data model |
| `storage.py` | Read and write JSON data |
| `services.py` | Add, update, delete, and search operations |
| `reports.py` | Totals, category summaries, and date summaries |
| `validators.py` | Validate user-provided values |
| `cli.py` | Menu, prompts, and formatted output |
| `config.py` | Application paths and configuration |
| `tests/` | Automated tests |

The separation is intentional:
- The CLI should not directly manipulate JSON files.
- Storage code should not display menus.
- Reporting functions should calculate results, not ask the user for input.
- Business logic should be usable from tests without running the complete application.

## 6. Design the Expense Data Model

An expense is a record containing related information. Use a dataclass to represent it.

```python
from dataclasses import dataclass
from datetime import date


@dataclass
class Expense:
    expense_id: int
    title: str
    amount: float
    category: str
    expense_date: date
    payment_method: str
```

Example object:

```python
expense = Expense(
    expense_id=1,
    title="Internet Bill",
    amount=799.0,
    category="Utilities",
    expense_date=date(2026, 12, 8),
    payment_method="UPI"
)
```

### 6.1 Add validation

Use `__post_init__()` to validate the record when it is created.

```python
def __post_init__(self) -> None:
    if self.expense_id <= 0:
        raise ValueError("Expense ID must be positive")

    if not self.title.strip():
        raise ValueError("Title cannot be empty")

    if self.amount <= 0:
        raise ValueError("Amount must be positive")

    if not self.category.strip():
        raise ValueError("Category cannot be empty")
```

You can also validate payment methods against a supported set.

```python
ALLOWED_PAYMENT_METHODS = {
    "Cash",
    "UPI",
    "Card",
    "Bank Transfer"
}
```

Normalize user input before comparing it. For example, `"upi"` and `"UPI"` should be treated consistently if the application is designed to be case-insensitive.

### 6.2 Why use `date` instead of a string?

A date object supports date comparisons and date arithmetic.

```python
from datetime import date

expense_date = date(2026, 12, 8)

print(expense_date.year)
print(expense_date.month)
print(expense_date.day)
```

A string such as `"08-12-2026"` is just text. It must be parsed before reliable date calculations can be performed.

## 7. Store Data in JSON

JSON is a convenient format for storing structured records.

A stored file might look like this:

```json
[
    {
        "expense_id": 1,
        "title": "Internet Bill",
        "amount": 799.0,
        "category": "Utilities",
        "expense_date": "2026-12-08",
        "payment_method": "UPI"
    },
    {
        "expense_id": 2,
        "title": "Groceries",
        "amount": 1250.0,
        "category": "Food",
        "expense_date": "2026-12-07",
        "payment_method": "Cash"
    }
]
```

### 7.1 Convert an expense into JSON-compatible data

A `date` object is not directly serializable by the standard JSON encoder. Convert it to an ISO-format string.

```python
def expense_to_dict(expense: Expense) -> dict[str, object]:
    return {
        "expense_id": expense.expense_id,
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "expense_date": expense.expense_date.isoformat(),
        "payment_method": expense.payment_method
    }
```

### 7.2 Convert stored data back into an expense

```python
def dict_to_expense(data: dict[str, object]) -> Expense:
    return Expense(
        expense_id=int(data["expense_id"]),
        title=str(data["title"]),
        amount=float(data["amount"]),
        category=str(data["category"]),
        expense_date=date.fromisoformat(
            str(data["expense_date"])
        ),
        payment_method=str(data["payment_method"])
    )
```

This example assumes the dictionary has already been checked for the required keys and valid values. Data loaded from a file should not automatically be trusted.

### 7.3 Implement storage functions

The storage module should provide functions with responsibilities such as:

```python
def load_expenses(file_path: Path) -> list[Expense]:
    """Load and return expense records from JSON."""
    ...

def save_expenses(
    file_path: Path,
    expenses: list[Expense]
) -> None:
    """Save expense records to JSON."""
    ...
```

The ellipses represent implementation work for the project.

Important storage behavior:
- Create the data directory if it does not exist.
- Treat a missing data file as an empty collection on the first run.
- Use UTF-8 encoding.
- Catch expected file and JSON decoding errors.
- Validate loaded records before using them.
- Avoid silently replacing corrupted data with an empty list.
- Write the complete updated collection after a successful operation.

For a more robust implementation, write new data to a temporary file and replace the original only after the write succeeds. This reduces the risk of leaving a partially written data file.

### 7.4 Important JSON and file exceptions

| Exception | Possible cause |
|---|---|
| `FileNotFoundError` | Data file does not exist |
| `PermissionError` | Application cannot access the file |
| `IsADirectoryError` | A directory was supplied where a file was expected |
| `json.JSONDecodeError` | File does not contain valid JSON |
| `TypeError` | A value cannot be serialized |
| `ValueError` | Stored data has an invalid value |

## 8. Implement Expense Operations

The service module contains the application's business logic.

### 8.1 Add an expense

A service function should accept a record and the current collection, or coordinate with the storage layer through a clearly defined interface.

```python
def add_expense(
    expenses: list[Expense],
    expense: Expense
) -> list[Expense]:
    ...
```

Responsibilities:

1. Confirm that the expense ID is not already in use.
2. Add the record.
3. Return the updated collection or save it through the storage layer.
4. Report duplicate IDs using a clear exception.

Do not generate IDs using the current list length. If a record is deleted, list length can cause an ID to be reused. A safer simple strategy is to use the highest existing ID plus one, with a special case for an empty collection.

### 8.2 View all expenses

Return records in a predictable order, such as newest date first.

```python
def sort_expenses(
    expenses: list[Expense]
) -> list[Expense]:
    return sorted(
        expenses,
        key=lambda expense: (
            expense.expense_date,
            expense.expense_id
        ),
        reverse=True
    )
```

Sorting creates a new list and does not modify the original list.

### 8.3 Search by ID

```python
def find_expense(
    expenses: list[Expense],
    expense_id: int
) -> Expense | None:
    for expense in expenses:
        if expense.expense_id == expense_id:
            return expense

    return None
```

Returning `None` indicates that no matching record was found. The CLI can then display a suitable message.

### 8.4 Filter by category

```python
def filter_by_category(
    expenses: list[Expense],
    category: str
) -> list[Expense]:
    normalized_category = category.strip().casefold()

    return [
        expense
        for expense in expenses
        if expense.category.casefold() == normalized_category
    ]
```

### 8.5 Filter by date range

```python
def filter_by_date_range(
    expenses: list[Expense],
    start_date: date,
    end_date: date
) -> list[Expense]:
    if start_date > end_date:
        raise ValueError("Start date cannot be after end date")

    return [
        expense
        for expense in expenses
        if start_date <= expense.expense_date <= end_date
    ]
```

This includes both the start date and end date.

### 8.6 Update an expense

An update operation should:
1. Find the record using its ID.
2. Confirm that the record exists.
3. Validate the new values.
4. Apply only the requested changes.
5. Save the updated collection.

Decide how the application should handle an ID field during updates. In this project, the ID should remain unchanged.

### 8.7 Delete an expense

A delete operation should:
1. Find the record.
2. Confirm that it exists.
3. Remove it from the collection.
4. Save the updated collection.

The CLI should ask for confirmation before deletion.

## 9. Generate Spending Reports

The reporting module should calculate information without interacting with the user.

### 9.1 Calculate total spending

```python
def calculate_total(
    expenses: list[Expense]
) -> float:
    return sum(expense.amount for expense in expenses)
```

For an empty collection, `sum()` returns `0`.

### 9.2 Calculate category-wise spending

```python
def category_totals(
    expenses: list[Expense]
) -> dict[str, float]:
    totals: dict[str, float] = {}

    for expense in expenses:
        category = expense.category
        totals[category] = (
            totals.get(category, 0.0) + expense.amount
        )

    return totals
```

Example output:

```text
Food          : 3,500.00
Utilities     : 1,200.00
Transport     :   850.00
Education     : 4,000.00
```

### 9.3 Calculate monthly spending

Group records by year and month.

```python
def monthly_totals(
    expenses: list[Expense]
) -> dict[tuple[int, int], float]:
    totals: dict[tuple[int, int], float] = {}

    for expense in expenses:
        key = (
            expense.expense_date.year,
            expense.expense_date.month
        )

        totals[key] = (
            totals.get(key, 0.0) + expense.amount
        )

    return totals
```

Using both year and month prevents expenses from different years from being grouped together incorrectly.

### 9.4 Additional report ideas

After the basic reports work, consider:
- Highest-value expense.
- Lowest-value expense.
- Average expense amount.
- Number of expenses per category.
- Spending during the current month.
- Spending during a selected year.
- Top five expense categories.

For an average, handle an empty collection explicitly instead of dividing by zero.

## 10. Export Data to CSV

JSON is useful for application storage. CSV is convenient for spreadsheet applications.

Use `csv.DictWriter` to export records.

```python
import csv

def export_expenses(
    file_path: Path,
    expenses: list[Expense]
) -> None:
    fieldnames = [
        "expense_id",
        "title",
        "amount",
        "category",
        "expense_date",
        "payment_method"
    ]

    with file_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for expense in expenses:
            writer.writerow(expense_to_dict(expense))
```

Before exporting, ensure the destination directory exists.

CSV stores values as text. When importing CSV data later, convert values such as IDs, amounts, and dates to their appropriate Python types and validate them.

## 11. Build the Command-Line Interface

The CLI is responsible for communicating with the user.

Its tasks include:
- Displaying the menu.
- Reading user input.
- Converting input into suitable types.
- Calling service functions.
- Displaying results and error messages.
- Repeating the menu until the user exits.

A simple menu loop:

```python
def run_menu() -> None:
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            handle_add_expense()
        elif choice == "2":
            handle_view_expenses()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
```

The handler functions should call the service layer rather than duplicating business logic.

### 11.1 Convert and validate input

`input()` always returns a string.

```python
amount_text = input("Enter amount: ")

try:
    amount = float(amount_text)
except ValueError:
    print("Please enter a valid numeric amount.")
```

Then validate the range:

```python
if amount <= 0:
    print("Amount must be greater than zero.")
```

Do not mix conversion, validation, storage, and reporting into one large menu function. Small functions are easier to test and maintain.

## 12. Add Logging

Logging records important application events.

Use the `logging` module rather than relying entirely on `print()` statements.

```python
import logging
from pathlib import Path

LOG_FILE = Path("logs") / "expense_tracker.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)
```

Example usage:

```python
logging.info("Expense added successfully")
logging.warning("Expense ID was not found")
logging.error("Unable to load expense data")
```

### Recommended log levels

| Level | When to use |
|---|---|
| `DEBUG` | Detailed information useful during development |
| `INFO` | Normal application events |
| `WARNING` | Unexpected situations that do not stop the application |
| `ERROR` | An operation failed |
| `CRITICAL` | A serious failure that may prevent continued operation |

Do not log passwords, secret keys, or unnecessary personal information.

## 13. Add Command-Line Arguments with argparse

The first version can start directly in menu mode. You can later add command-line options.

```bash
python main.py
python main.py --summary
python main.py --export expenses.csv
```

Use `argparse` to define supported options.

```python
import argparse

def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Command-Line Expense Tracker"
    )

    parser.add_argument(
        "--summary",
        action="store_true",
        help="Display spending summary"
    )

    parser.add_argument(
        "--export",
        metavar="FILE",
        help="Export expenses to a CSV file"
    )

    return parser
```

The application should parse the arguments and call the corresponding service or reporting function.

Do not let argument parsing become mixed into the data model or storage module.

## 14. Application Entry Point

The `main.py` file should coordinate application startup.

```python
def main() -> None:
    # Load configuration.
    # Load stored expenses.
    # Parse command-line arguments.
    # Run the requested operation or menu.
    pass


if __name__ == "__main__":
    main()
```

The `if __name__ == "__main__":` guard prevents the application from automatically starting when another module imports `main.py`.

Keep the entry point short. Detailed behavior belongs in the modules responsible for it.

---

# Part B — Testing the Project

## 15. Create a Test Plan

Do not wait until the application is completely finished before testing it. Test each module as you implement it.

| Component | Test cases |
|---|---|
| Expense model | Valid record, empty title, negative amount, invalid ID |
| Storage | Missing file, valid JSON, invalid JSON, save and reload |
| Add operation | New ID, duplicate ID |
| Search | Existing ID, missing ID |
| Update | Existing record, missing record, invalid values |
| Delete | Existing record, missing record |
| Filters | Matching category, no match, valid date range, invalid range |
| Reports | Empty data, one record, multiple categories |
| CSV export | Header, rows, empty collection |
| CLI | Valid choice, invalid choice, exit |

## 16. Example Unit Tests

Suppose `reports.py` contains:

```python
def calculate_total(expenses: list[Expense]) -> float:
    return sum(expense.amount for expense in expenses)
```

A unittest could be:

```python
import unittest
from datetime import date

from models import Expense
from reports import calculate_total


class TestReports(unittest.TestCase):

    def setUp(self):
        self.expenses = [
            Expense(
                1, "Food", 500.0, "Food",
                date(2026, 12, 1), "Cash"
            ),
            Expense(
                2, "Internet", 800.0, "Utilities",
                date(2026, 12, 2), "UPI"
            )
        ]

    def test_calculate_total(self):
        self.assertEqual(
            calculate_total(self.expenses),
            1300.0
        )

    def test_empty_expenses(self):
        self.assertEqual(calculate_total([]), 0)


if __name__ == "__main__":
    unittest.main()
```

### Why use `setUp()`?

It creates fresh test data before each test method. Each test can run independently.

### Why test an empty list?

Empty input is a common boundary case. A function that works for ordinary input may still fail when it receives no records.

## 17. Test File Operations Safely

Tests should not overwrite your real expense data.

Use `tempfile.TemporaryDirectory` or `tempfile.NamedTemporaryFile` to create temporary test files.

```python
import tempfile
import unittest
from pathlib import Path


class TestStoragePaths(unittest.TestCase):

    def test_temporary_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "expenses.json"

            file_path.write_text("[]", encoding="utf-8")

            self.assertTrue(file_path.exists())
            self.assertEqual(
                file_path.read_text(encoding="utf-8"),
                "[]"
            )
```

Temporary directories are cleaned up after the context exits.

For storage tests, pass the temporary file path into your storage functions. Avoid hardcoding the production data path inside those functions.

## 18. Test Error Conditions

A test should verify that invalid operations fail in the expected way.

```python
def test_negative_amount(self):
    with self.assertRaises(ValueError):
        Expense(
            1,
            "Invalid expense",
            -100.0,
            "Food",
            date(2026, 12, 1),
            "Cash"
        )
```

Test at least:
- Invalid amounts.
- Invalid dates.
- Duplicate IDs.
- Missing IDs.
- Invalid date ranges.
- Corrupted JSON.
- Unavailable file paths.

## 19. Run the Test Suite

Using unittest:

```bash
python -m unittest discover -s tests -v
```

Using pytest, if installed:

```bash
pytest -v
```

A useful development cycle is:

1. Implement a small feature.
2. Run its focused tests.
3. Fix failures.
4. Run the complete test suite.
5. Try the feature manually through the CLI.
6. Refactor if needed.
7. Run the tests again.

A passing test suite does not prove that a program has no defects. It provides evidence that the tested behaviors work for the tested cases.

---

# Part C — Final Project Development Plan

## 20. Implement the Project in Stages

Build the project incrementally. Do not attempt to write every module at once.

### Stage 1 — Project setup

- Create the project directory.
- Create the `data`, `exports`, `logs`, and `tests` folders.
- Create the Python modules.
- Confirm that Python can import the modules.
- Add the application entry point.

### Stage 2 — Data model

- Create the `Expense` dataclass.
- Add type hints.
- Add validation.
- Test valid and invalid records.

Expected result: You can create valid expense objects and reject invalid ones.

### Stage 3 — JSON storage

- Implement serialization.
- Implement deserialization.
- Implement `load_expenses()`.
- Implement `save_expenses()`.
- Handle missing and corrupted files.
- Write storage tests using temporary files.

Expected result: You can save records, close the application, and load them again.

### Stage 4 — Core expense operations

- Add an expense.
- View all expenses.
- Search by ID.
- Filter by category.
- Filter by date range.
- Update an expense.
- Delete an expense.

Expected result: All basic operations work without depending on menu input.

### Stage 5 — Reports

- Calculate total spending.
- Calculate category-wise totals.
- Calculate monthly totals.
- Handle empty collections.
- Test report calculations.

Expected result: Reports return correct results for normal and boundary cases.

### Stage 6 — CLI

- Create the main menu.
- Implement one handler per operation.
- Validate input.
- Display records in a readable format.
- Confirm deletion.
- Keep the menu running until the user exits.

Expected result: A user can operate the application from the terminal.

### Stage 7 — CSV export

- Export all records.
- Include column headings.
- Use UTF-8 encoding.
- Handle an empty collection.
- Confirm that the generated CSV opens correctly in a spreadsheet application.

Expected result: Records can be exported for external analysis.

### Stage 8 — Logging and command-line options

- Configure a log file.
- Record important operations and failures.
- Add `--summary`.
- Add `--export`.
- Keep menu mode as the default behavior.

Expected result: The application supports both interactive and selected command-line operations.

### Stage 9 — Testing and refinement

- Complete model tests.
- Complete storage tests.
- Complete service tests.
- Complete reporting tests.
- Test invalid user input.
- Run the complete test suite.
- Refactor duplicated code.
- Review error messages.

Expected result: The application is organized, repeatable, and reasonably reliable for local use.

### Stage 10 — Documentation

Create a `README.md` containing:

1. Project name.
2. Project description.
3. Features.
4. Python version requirement.
5. Project structure.
6. Setup instructions.
7. How to run the application.
8. Example menu usage.
9. How to run tests.
10. Known limitations.

Documentation should describe the application as it actually works. Do not claim that an unfinished feature is implemented.

## 21. Definition of a Good First Version

The first version is ready for review when:

- A user can add, view, search, update, and delete expenses.
- Records remain available after restarting the application.
- Invalid input is handled clearly.
- Reports produce correct totals.
- CSV export works.
- The code is separated into meaningful modules.
- Important functions have type hints.
- Data records use a suitable model.
- Core functionality has automated tests.
- The application has basic usage documentation.

## 22. Possible Future Improvements

After the basic project works, consider extending it:

- Replace JSON storage with SQLite.
- Add monthly and yearly budgets.
- Add recurring expense support.
- Add income records.
- Add charts using Matplotlib.
- Add a graphical interface.
- Add a web API.
- Add user accounts and authentication.
- Add backup and restore.
- Add stronger validation for imported files.

Implement one improvement at a time. Keep the original working version stable while experimenting with extensions.

---

# Part D — Final Python Foundations Revision

## 23. Days 1–5: Python Fundamentals

### Day 1 — Python Setup and Execution

Revise:
- What Python is.
- Installing and checking Python.
- Running Python in the terminal.
- Interactive interpreter vs script execution.
- Creating and running `.py` files.
- Comments and basic output.
- Understanding syntax errors.

Important commands:

```bash
python --version
python
python program.py
```

### Day 2 — Variables and Data Types

Revise:
- Variables and naming rules.
- Integers, floats, strings, and booleans.
- Type conversion.
- `type()` and `isinstance()`.
- Dynamic typing.
- `None`.

Important functions:

```python
type(value)
isinstance(value, int)
int("10")
float("10.5")
str(100)
bool(1)
```

### Day 3 — Operators and Expressions

Revise:
- Arithmetic operators.
- Comparison operators.
- Assignment operators.
- Logical operators.
- Membership operators.
- Identity operators.
- Operator precedence.
- Short-circuit evaluation.

Remember:
- `==` compares values.
- `is` checks object identity.
- `in` checks membership.
- `and` and `or` short-circuit.

### Day 4 — Conditional Statements

Revise:
- `if`, `elif`, and `else`.
- Nested conditions.
- Truthy and falsy values.
- Conditional expressions.
- Combining conditions.
- Input validation using conditions.

Example:

```python
if marks >= 75:
    grade = "Distinction"
elif marks >= 60:
    grade = "First Class"
elif marks >= 40:
    grade = "Pass"
else:
    grade = "Fail"
```

### Day 5 — Loops

Revise:
- `for` and `while`.
- `range()`.
- `break`, `continue`, and `pass`.
- Nested loops.
- Loop `else`.
- Sentinel-controlled loops.
- Infinite loop prevention.

Remember: a loop's `else` block runs when the loop finishes normally, not when it exits through `break`.

## 24. Days 6–10: Core Data Structures

### Day 6 — Strings

Revise:
- String creation and indexing.
- Slicing.
- Immutability.
- String concatenation and repetition.
- Membership.
- String methods.
- Formatting and f-strings.

Useful methods:

```python
text.lower()
text.upper()
text.strip()
text.split()
separator.join(items)
text.replace(old, new)
text.find(substring)
text.startswith(prefix)
text.endswith(suffix)
```

### Day 7 — Lists

Revise:
- List creation and indexing.
- Slicing.
- Mutability.
- Adding and removing elements.
- Updating elements.
- Sorting and reversing.
- Nested lists.
- List copying.

Important methods:

```python
items.append(value)
items.extend(values)
items.insert(index, value)
items.remove(value)
items.pop(index)
items.clear()
items.index(value)
items.count(value)
items.sort()
items.reverse()
```

Remember: `sort()` changes the list in place and returns `None`; `sorted()` creates a new sorted list.

### Day 8 — Tuples and Sets

Revise:
- Tuple creation and unpacking.
- Tuple immutability.
- Set uniqueness.
- Hashable elements.
- Set operations.
- `frozenset`.

Important set operations:

```python
a | b
a & b
a - b
a ^ b
```

Remember: `{}` creates an empty dictionary, while `set()` creates an empty set.

### Day 9 — Dictionaries

Revise:
- Key-value pairs.
- Accessing and updating values.
- Adding and deleting entries.
- Dictionary iteration.
- Nested dictionaries.
- Dictionary methods.
- Membership and key uniqueness.

Important methods:

```python
data.get(key)
data.keys()
data.values()
data.items()
data.update(other)
data.pop(key)
data.setdefault(key, default)
```

### Day 10 — Comprehensions and Unpacking

Revise:
- List comprehensions.
- Set comprehensions.
- Dictionary comprehensions.
- Generator expressions.
- Iterable unpacking.
- Extended unpacking.
- `enumerate()` and `zip()`.

Example:

```python
squares = [number ** 2 for number in range(1, 6)]
```

Use comprehensions for concise transformations, but prefer ordinary loops when the logic becomes difficult to read.

## 25. Days 11–15: Reusable Code

### Day 11 — Built-in Functions

Revise commonly used functions:

```python
print()
input()
len()
type()
isinstance()
range()
enumerate()
zip()
sorted()
sum()
min()
max()
abs()
round()
pow()
divmod()
all()
any()
map()
filter()
```

Understand which functions return a value, which may return an iterator, and which primarily produce output or modify state.

### Day 12 — Mutability, References and Copying

Revise:
- Mutable and immutable objects.
- Object references.
- Aliasing.
- Shallow copy.
- Deep copy.
- `id()`.
- `copy.copy()`.
- `copy.deepcopy()`.

Remember: assignment creates another reference; it does not automatically copy an object.

### Day 13 — Functions

Revise:
- Defining and calling functions.
- Parameters and arguments.
- Return values.
- Positional and keyword arguments.
- Default arguments.
- Scope and LEGB.
- `global` and `nonlocal`.
- Docstrings.
- Mutable default argument pitfalls.

### Day 14 — Advanced Function Arguments

Revise:
- `*args`.
- `**kwargs`.
- Keyword-only parameters.
- Positional-only parameters.
- Argument unpacking.
- First-class functions.
- Lambda functions.
- Closures.
- Higher-order functions.

Example:

```python
def display(name, /, *, active=True):
    print(name, active)
```

The `/` marks positional-only parameters, and `*` marks the beginning of keyword-only parameters.

### Day 15 — Modules, Packages and Virtual Environments

Revise:
- Importing modules.
- Standard-library modules.
- Creating your own modules.
- Packages and `__init__.py`.
- Import paths.
- `if __name__ == "__main__":`.
- pip.
- Virtual environments.
- `requirements.txt`.

Important commands:

```bash
python -m venv .venv
python -m pip install package_name
python -m pip freeze
python -m pip install -r requirements.txt
```

## 26. Days 16–20: Errors, Files and Data

### Day 16 — Exception Handling

Revise:
- Syntax, runtime, and logical errors.
- `try`, `except`, `else`, and `finally`.
- Multiple exception handlers.
- `raise`.
- Custom exceptions.
- Exception propagation.
- Exception chaining.
- Assertions.

Remember: catch specific exceptions when possible. Do not hide unexpected errors with broad exception handling.

### Day 17 — File Handling

Revise:
- `open()`.
- Read, write, and append modes.
- `read()`, `readline()`, and `readlines()`.
- `write()` and `writelines()`.
- File iteration.
- Context managers.
- File pointers.
- Encoding.
- Text and binary files.

Prefer:

```python
with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

### Day 18 — JSON and CSV

Revise:
- JSON objects and arrays.
- Python-to-JSON conversion.
- `json.dumps()` and `json.loads()`.
- `json.dump()` and `json.load()`.
- CSV reader and writer.
- `DictReader` and `DictWriter`.
- Encoding and CSV formatting.
- Data validation.

Remember: JSON does not directly support every Python object type. Convert unsupported values, such as dates, into a supported representation.

### Day 19 — os, pathlib and shutil

Revise:
- Current working directory.
- File and directory operations.
- Path joining.
- Absolute and relative paths.
- Directory traversal.
- Environment variables.
- File copying and moving.
- Directory copying and deletion.
- Archive creation.

Prefer `pathlib.Path` for readable, object-oriented path handling in modern Python.

### Day 20 — datetime and time

Revise:
- `date`, `time`, and `datetime`.
- `timedelta`.
- Formatting and parsing.
- Timestamps.
- Time zones.
- Naive and aware datetimes.
- Measuring elapsed time.

Important methods:

```python
datetime.now()
date.today()
datetime.strptime(text, format_string)
value.strftime(format_string)
```

Use timezone-aware datetimes when working with real-world timestamps across time zones.

## 27. Days 21–25: Standard Library and Functional Tools

### Day 21 — random and secrets

Revise:
- Random numbers.
- Random choices.
- Shuffling.
- Sampling.
- Reproducibility with seeds.
- Secure random values.

Important functions:

```python
random.random()
random.randint(a, b)
random.choice(sequence)
random.shuffle(items)
random.sample(population, k)
secrets.choice(sequence)
secrets.token_hex()
```

Use `secrets` rather than `random` for security-sensitive tokens.

### Day 22 — math and statistics

Revise:
- Mathematical constants.
- Rounding and absolute values.
- Powers and roots.
- Trigonometry.
- Factorials and greatest common divisors.
- Mean, median, mode, variance, and standard deviation.

Useful functions:

```python
math.sqrt(value)
math.ceil(value)
math.floor(value)
math.factorial(value)
math.gcd(a, b)
statistics.mean(values)
statistics.median(values)
statistics.mode(values)
statistics.stdev(values)
```

Understand the difference between population and sample statistics.

### Day 23 — collections

Revise:
- `Counter`.
- `defaultdict`.
- `deque`.
- `namedtuple`.
- `ChainMap`.
- Specialized container behavior.

Examples:

```python
from collections import Counter, defaultdict, deque

counts = Counter(["A", "B", "A"])
groups = defaultdict(list)
queue = deque()
```

Choose the collection that matches the problem rather than using a normal list or dictionary for every situation.

### Day 24 — itertools and functools

Revise:
- Iteration tools.
- Infinite iterators.
- Combinations and permutations.
- Grouping and chaining.
- Accumulation.
- `reduce()`.
- `partial()`.
- `lru_cache()` and `cache()`.
- `wraps()`.

Important functions:

```python
itertools.chain()
itertools.product()
itertools.permutations()
itertools.combinations()
itertools.accumulate()
functools.reduce()
functools.partial()
functools.lru_cache()
```

Remember: many itertools functions produce lazy iterators rather than complete lists.

### Day 25 — re, sys and Environment Variables

Revise:
- Regular expression patterns.
- Character classes.
- Quantifiers.
- Groups.
- `re.search()`, `re.match()`, and `re.findall()`.
- Substitution and splitting.
- Command-line arguments through `sys.argv`.
- Python runtime information.
- Environment variables.

Important functions:

```python
re.search(pattern, text)
re.findall(pattern, text)
re.sub(pattern, replacement, text)
sys.argv
sys.exit()
os.getenv("VARIABLE_NAME")
```

Use raw strings for regular expression patterns when appropriate:

```python
pattern = r"\d{4}"
```

## 28. Days 26–30: Professional Python Development

### Day 26 — Logging and Command-Line Programs

Revise:
- Logging levels.
- Log formatting.
- File and console logging.
- Command-line argument parsing.
- `argparse`.
- Program entry points.
- User-friendly CLI design.

### Day 27 — Object-Oriented Programming

Revise:
- Classes and objects.
- Constructors and attributes.
- Instance, class, and static methods.
- Encapsulation.
- Inheritance.
- Method overriding.
- `super()`.
- Polymorphism.
- Composition.
- Dunder methods.
- Abstract base classes.

### Day 28 — Iterators, Generators, Decorators and Context Managers

Revise:
- Iterable vs iterator.
- `iter()` and `next()`.
- `StopIteration`.
- Generator functions and `yield`.
- Generator expressions.
- Lazy evaluation.
- Decorator functions.
- `functools.wraps`.
- `with` statements.
- `__enter__()` and `__exit__()`.
- `contextlib`.

### Day 29 — Type Hints, Dataclasses and Testing

Revise:
- Variable and function annotations.
- Collection annotations.
- Union types.
- `Any`, `Callable`, `Literal`, `TypedDict`, and `Protocol`.
- Generic types.
- Static type checking.
- Dataclass fields and defaults.
- `default_factory`.
- `__post_init__()`.
- Frozen dataclasses.
- `unittest` and pytest.
- Fixtures, parametrization, and mocking.

### Day 30 — Mini Project and Final Revision

Apply the concepts through a complete application.

Focus on:
- Requirements and program design.
- Project structure.
- Data modeling.
- Storage.
- Business logic.
- CLI.
- Reporting.
- Logging.
- Testing.
- Documentation.
- Code quality.

---

# Part E — Final Practice and Self-Assessment

## 29. Core Python Coding Challenges

Attempt these without looking at your earlier solutions first.

### Fundamentals

1. Write a program to check whether a number is even or odd.
2. Find the largest of three numbers.
3. Calculate factorial using a loop.
4. Check whether a number is prime.
5. Generate a multiplication table.
6. Reverse a string without using slicing.
7. Check whether a string is a palindrome.
8. Count vowels, consonants, digits, and spaces.
9. Find the second-largest unique number in a list.
10. Remove duplicates from a list while preserving order.

### Data structures and functions

11. Count the frequency of each word in a sentence.
12. Merge two dictionaries.
13. Find common and unique elements between two lists.
14. Sort a list of dictionaries using a selected key.
15. Group records by category.
16. Write a function that accepts any number of positional arguments.
17. Write a function that accepts keyword arguments and formats them.
18. Create a decorator that measures execution time.
19. Create a generator that yields Fibonacci numbers.
20. Write a context manager or use `contextlib` to manage a resource.

### Files and modules

21. Read a text file and count its lines, words, and characters.
22. Write a program that copies a file safely.
23. Read JSON data and validate required fields.
24. Read a CSV file and calculate a column total.
25. Create a module and import it into another program.

### OOP and professional practices

26. Create a bank account class with deposit and withdrawal methods.
27. Create an employee dataclass and calculate annual salary.
28. Create a custom exception for an invalid transaction.
29. Add type hints to a set of existing functions.
30. Write unit tests for a function that calculates an average.

## 30. Project Design Questions

1. How would you divide a medium-sized Python application into modules?
2. Why should business logic be separated from user-interface code?
3. When would you choose JSON instead of CSV?
4. When would SQLite be a better choice than JSON?
5. How should an application handle a missing data file?
6. How should it handle corrupted JSON?
7. Why should file paths be configurable?
8. How can you prevent duplicate record IDs?
9. How would you test file operations without modifying real data?
10. Why should validation happen at application boundaries?
11. What information should be logged?
12. What information should not be logged?
13. How can you make a command-line application easier to use?
14. What makes a function easy to test?
15. How would you add a new feature without breaking existing behavior?

## 31. Python Interview Revision Questions

1. What are the main characteristics of Python?
2. What is dynamic typing?
3. What is the difference between mutable and immutable objects?
4. What is the difference between a list and a tuple?
5. What is the difference between a set and a dictionary?
6. What is the difference between `==` and `is`?
7. What is the LEGB scope rule?
8. What are `*args` and `**kwargs`?
9. What is a lambda function?
10. What is a closure?
11. What is a decorator?
12. What is a generator?
13. What is the difference between an iterable and an iterator?
14. What is lazy evaluation?
15. What is a context manager?
16. What is the purpose of `with`?
17. What is exception propagation?
18. What is the difference between `raise` and `assert`?
19. What is a module?
20. What is a package?
21. Why are virtual environments useful?
22. What is the difference between JSON and CSV?
23. What is the difference between shallow copy and deep copy?
24. What is the difference between `sort()` and `sorted()`?
25. What is the difference between `append()` and `extend()`?
26. What is the purpose of `enumerate()`?
27. What is the purpose of `zip()`?
28. What is the purpose of `defaultdict`?
29. What is the purpose of `Counter`?
30. What is the difference between `random` and `secrets`?
31. What is the difference between `datetime` and `time`?
32. What is a regular expression?
33. What is the purpose of logging?
34. What is the purpose of `argparse`?
35. What is inheritance?
36. What is polymorphism?
37. What is composition?
38. What is method resolution order?
39. What is a dataclass?
40. What are type hints?
41. Do type hints enforce runtime types?
42. What is a unit test?
43. What is regression testing?
44. What is mocking?
45. Why should tests be independent?

---

# Part F — Code Quality and Development Practices

## 32. Writing Maintainable Python

A program can produce correct results and still be difficult to understand or maintain.

### 32.1 Use meaningful names

Prefer:

```python
total_expenses = calculate_total(expenses)
```

Instead of:

```python
x = calc(e)
```

Names should communicate purpose.

### 32.2 Keep functions focused

A function should have a clear responsibility.

Prefer separate functions for:
- Reading input.
- Validating input.
- Calculating results.
- Saving data.
- Displaying output.

### 32.3 Avoid unnecessary repetition

If the same logic appears in several places, consider extracting it into a reusable function.

Do not create abstractions for every repeated line automatically. The abstraction should make the code clearer.

### 32.4 Handle exceptions at the right level

A low-level function should raise a meaningful exception when an operation fails. A higher-level layer can decide how to communicate that failure to the user.

Avoid catching every exception and continuing as if the operation succeeded.

### 32.5 Use type hints where useful

Annotate public functions and important data structures. Keep annotations accurate and readable.

### 32.6 Write tests while developing

Testing should be part of the development process, not only a final activity.

### 32.7 Follow consistent formatting

Use consistent indentation, spacing, and naming. Python's common style conventions are described in PEP 8.

A formatter such as Black can help maintain consistent formatting. A linter such as Ruff can identify common issues and style problems.

These are optional development tools, not requirements for the standard-library project.

## 33. A Simple Code Review Process

When reviewing your own code, ask:

**Correctness**
- Does it produce the expected result?
- Does it handle empty and invalid input?
- Are boundary cases handled?

**Readability**
- Are names meaningful?
- Are functions focused?
- Is the logic easy to follow?

**Reliability**
- Are files closed correctly?
- Are exceptions handled appropriately?
- Can a failed operation corrupt stored data?

**Maintainability**
- Is code separated into suitable modules?
- Is duplicated logic minimized?
- Are type hints accurate?

**Testing**
- Are normal cases tested?
- Are edge cases tested?
- Are expected exceptions tested?
- Can tests run independently?

## 34. Final Revision Summary

The 30-day Python Foundations roadmap moves from basic syntax to building maintainable applications.

The major areas are:

1. **Fundamentals:** Variables, data types, operators, conditions, and loops.
2. **Data structures:** Strings, lists, tuples, sets, dictionaries, comprehensions, and unpacking.
3. **Reusable programming:** Built-in functions, functions, arguments, scope, modules, and packages.
4. **Reliable data processing:** Exceptions, files, JSON, CSV, paths, dates, and times.
5. **Standard-library tools:** Randomness, mathematics, statistics, collections, itertools, functools, regular expressions, and system interfaces.
6. **Application development:** Logging, command-line programs, OOP, iterators, generators, decorators, and context managers.
7. **Code quality:** Type hints, dataclasses, testing, project organization, and documentation.

The most important outcome is not memorizing every method or function. It is learning how to:
- Break a problem into smaller tasks.
- Select suitable Python data structures.
- Write reusable functions.
- Organize code into modules.
- Handle invalid input and unexpected errors.
- Store and process data.
- Test program behavior.
- Read documentation and debug problems independently.

**The best way to retain Python is to keep building.** After completing the Expense Tracker, choose another small problem, design its requirements, implement it in stages, and test it. The ability to turn a problem into a working, maintainable program is the real result of this foundation.
