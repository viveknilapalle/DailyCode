"""
practical_args_kwargs.py
------------------------
Practical function-building tasks using *args and **kwargs (Q37-Q42):
  37 - Student result summary (*args)
  38 - Employee profile (**kwargs)
  39 - Product invoice (*args + keyword-only tax)
  40 - Report summary (title, numeric values, optional metadata)
  41 - Report summary that returns a formatted string
  42 - Report summary with input validation

How to use: run the file, type a question number (37-42) and press Enter.
Type 'm' to show the menu again, or 0 to quit.
"""

# ======================================================================
#  Registry: the @question decorator stores each task in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("F - Practical *args / **kwargs Tasks", 37, 42),
]


def question(number, title):
    """Register a function as task `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


def is_number(value):
    """True for int/float values; bool is excluded because True == 1."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


# ======================================================================
#  REUSABLE FUNCTIONS (the demos below call these)
# ======================================================================
def result_summary(student_name, *marks):
    """Return a summary dictionary for a student from any number of marks."""
    if not marks:
        return {"name": student_name, "subjects": 0, "total": 0,
                "average": 0, "highest": None, "lowest": None}
    total = sum(marks)
    return {
        "name": student_name,
        "subjects": len(marks),
        "total": total,
        "average": round(total / len(marks), 2),
        "highest": max(marks),
        "lowest": min(marks),
    }


def employee_profile(name, emp_id, **details):
    """Print an employee profile; any extra details are listed automatically."""
    print("=" * 30)
    print(f"Employee: {name} (ID: {emp_id})")
    print("=" * 30)
    for key, value in details.items():
        label = key.replace("_", " ").title()  # e.g. join_date -> Join Date
        print(f"{label:<14}: {value}")


def product_invoice(*prices, tax_percent=0):
    """
    Build an invoice from any number of prices.
    tax_percent is keyword-only (it comes after *prices), so it must be
    written as tax_percent=... and can never be mistaken for a price.
    """
    subtotal = sum(prices)
    tax = subtotal * tax_percent / 100
    return {
        "items": len(prices),
        "subtotal": round(subtotal, 2),
        "tax": round(tax, 2),
        "total": round(subtotal + tax, 2),
    }


def print_report_summary(title, *values, **metadata):
    """Version 1 (Q40): prints the report directly."""
    print(f"=== {title} ===")
    print("Count  :", len(values))
    print("Total  :", sum(values))
    print("Average:", round(sum(values) / len(values), 2) if values else "n/a")
    for key, value in metadata.items():
        print(f"{key.capitalize()}: {value}")


def format_report(title, *values, **metadata):
    """Version 2 (Q41): builds and RETURNS the report as a string."""
    lines = [f"=== {title} ==="]
    lines.append(f"Count  : {len(values)}")
    lines.append(f"Total  : {sum(values)}")
    if values:
        lines.append(f"Average: {sum(values) / len(values):.2f}")
        lines.append(f"Highest: {max(values)}")
        lines.append(f"Lowest : {min(values)}")
    for key, value in metadata.items():
        lines.append(f"{key.capitalize()}: {value}")
    return "\n".join(lines)


def safe_report(title, *values, **metadata):
    """
    Version 3 (Q42): validates the input, then reuses format_report().

    Raises:
        ValueError: if no values are supplied or the title is empty.
        TypeError: if any value is not a number.
    """
    if not str(title).strip():
        raise ValueError("Title must not be empty.")
    if not values:
        raise ValueError("At least one numeric value is required.")
    bad = [v for v in values if not is_number(v)]
    if bad:
        raise TypeError(f"Non-numeric values found: {bad}")
    return format_report(title, *values, **metadata)


# ======================================================================
#  F - PRACTICAL TASKS (demos)
# ======================================================================
@question(37, "Student result summary (*args)")
def q37():
    print(result_summary("Asha", 85, 92, 78, 64))
    print(result_summary("Ravi"))  # no marks supplied


@question(38, "Employee profile (**kwargs)")
def q38():
    employee_profile("Meena", 7, department="IT", salary=60000, join_date="2022-04-01")
    employee_profile("John", 12)  # no optional details


@question(39, "Invoice with keyword-only tax")
def q39():
    invoice = product_invoice(499.99, 150, 75.50, tax_percent=18)
    for key, value in invoice.items():
        print(f"{key:<9}: {value}")
    print("No tax given:", product_invoice(100, 200))
    try:
        product_invoice(100, 200, 18)  # 18 is treated as a price, not tax
        print("Note: a bare 18 was counted as a third price, not tax.")
    except TypeError as err:
        print("TypeError:", err)


@question(40, "Report summary (prints directly)")
def q40():
    print_report_summary("Monthly Sales", 1200, 1500, 900, author="Asha", month="Nov")


@question(41, "Report summary (returns a string)")
def q41():
    report = format_report("Monthly Sales", 1200, 1500, 900, author="Asha", month="Nov")
    print(report)
    print("\nLength of returned string:", len(report), "characters")


@question(42, "Report summary with validation")
def q42():
    tests = [
        ("Valid input", ("Exam Scores", 80, 92.5, 70), {"class": "10A"}),
        ("Empty input", ("Exam Scores",), {}),
        ("Non-numeric", ("Exam Scores", 80, "ninety", 70), {}),
        ("Boolean value", ("Exam Scores", 80, True), {}),
        ("Empty title", ("  ", 1, 2), {}),
    ]
    for label, args, kwargs in tests:
        print(f"\n[{label}]")
        try:
            print(safe_report(*args, **kwargs))
        except (ValueError, TypeError) as err:
            print(f"{type(err).__name__}: {err}")


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    """Print all tasks grouped by section."""
    print("\n" + "=" * 54)
    print("     Practical *args / **kwargs Tasks")
    print("=" * 54)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
    """Ask for a task number repeatedly and run the matching demo."""
    show_menu()
    while True:
        choice = input("\nQuestion number (m = menu, 0 = exit): ").strip().lower()

        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 37 to 42.")
            continue

        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Q{number}: {title} ---")
        func()


if __name__ == "__main__":
    main()