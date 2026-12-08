"""
practical_functions.py
----------------------
12 practical function-building challenges:
  A - Calculator (basic operations, menu, extended operations)
  B - Data helper functions (lists, dictionaries, strings, transactions)
  C - Validation and a mini student-result project
"""

# ======================================================================
#  Registry: the @question decorator stores each challenge in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - Calculator", 1, 3),
    ("B - Data Helper Functions", 4, 10),
    ("C - Validation & Mini Project", 11, 12),
]


def question(number, title):
    """Register a function as challenge `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  REUSABLE FUNCTIONS (the building blocks that the demos below call)
# ======================================================================

# ---- Calculator operations ----
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    """Return a / b, or None when dividing by zero."""
    if b == 0:
        return None
    return a / b


def modulus(a, b):
    return None if b == 0 else a % b


def power(a, b):
    return a ** b


def floor_divide(a, b):
    return None if b == 0 else a // b


def read_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Invalid number, try again.")


def run_calculator(operations):
    """
    Menu-driven calculator.
    `operations` maps a menu choice to (label, symbol, function), so the same
    loop handles the basic and the extended calculator.
    """
    while True:
        print("\n--- Calculator ---")
        for key, (label, _, _) in operations.items():
            print(f"{key}. {label}")
        print("0. Back")
        choice = input("Choice: ").strip()

        if choice == "0":
            break
        if choice not in operations:
            print("Invalid choice.")
            continue

        label, symbol, func = operations[choice]
        a = read_number("First number : ")
        b = read_number("Second number: ")
        result = func(a, b)
        if result is None:
            print("Error: division by zero is not allowed.")
        else:
            print(f"{a:g} {symbol} {b:g} = {result:g}")


# ---- Data helper functions ----
def average(numbers):
    """Average of a list; returns None for an empty list."""
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def mark_statistics(marks):
    """Return highest, lowest, total and average as a dictionary."""
    if not marks:
        return None
    total = sum(marks)
    return {
        "highest": max(marks),
        "lowest": min(marks),
        "total": total,
        "average": round(total / len(marks), 2),
    }


def split_even_odd(numbers):
    """Return (evens, odds) as two separate lists."""
    evens = [n for n in numbers if n % 2 == 0]
    odds = [n for n in numbers if n % 2 != 0]
    return evens, odds


def most_expensive(products):
    """Return the product dictionary with the highest price (None if empty)."""
    if not products:
        return None
    return max(products, key=lambda p: p["price"])


def count_words(sentence):
    """Number of words; split() also copes with extra spaces."""
    return len(sentence.split())


def names_starting_with(names, letter):
    """Names beginning with `letter` (case-insensitive)."""
    letter = letter.lower()
    return [n for n in names if n.lower().startswith(letter)]


def summarize_transactions(amounts):
    """Positive amounts are income, negative are expenses. Returns (income, expenses)."""
    income = sum(a for a in amounts if a > 0)
    expenses = -sum(a for a in amounts if a < 0)  # shown as a positive number
    return income, expenses


def is_valid_age(age, minimum=18, maximum=60):
    """True only when `age` is a whole number inside [minimum, maximum]."""
    if isinstance(age, bool) or not isinstance(age, int):
        return False
    return minimum <= age <= maximum


# ---- Student result mini project ----
def get_student_input():
    """Input step: read name and marks, return (name, marks_dict)."""
    name = input("Student name: ").strip() or "Unknown"
    count = int(read_number("Number of subjects: "))
    marks = {}
    for i in range(1, count + 1):
        subject = input(f"  Subject {i} name: ").strip() or f"Subject {i}"
        marks[subject] = read_number(f"  Marks in {subject}: ")
    return name, marks


def calculate_total(marks):
    return sum(marks.values())


def calculate_average(marks):
    return calculate_total(marks) / len(marks) if marks else 0


def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    if avg >= 80:
        return "A"
    if avg >= 70:
        return "B"
    if avg >= 60:
        return "C"
    if avg >= 40:
        return "D"
    return "F"


def display_result(name, marks, total, avg, grade):
    """Output step: print the final report card."""
    print("\n" + "-" * 32)
    print(f"Result for {name}")
    print("-" * 32)
    for subject, m in marks.items():
        print(f"  {subject:<15}{m:>8g}")
    print("-" * 32)
    print(f"  Total   : {total:g}")
    print(f"  Average : {avg:.2f}")
    print(f"  Grade   : {grade}")


# ======================================================================
#  A - CALCULATOR
# ======================================================================
@question(1, "Add, subtract, multiply, divide functions")
def q1():
    a, b = 20, 4
    print(f"add({a}, {b})      = {add(a, b)}")
    print(f"subtract({a}, {b}) = {subtract(a, b)}")
    print(f"multiply({a}, {b}) = {multiply(a, b)}")
    print(f"divide({a}, {b})   = {divide(a, b)}")
    print(f"divide({a}, 0)   = {divide(a, 0)}  <- None means 'cannot divide by zero'")


@question(2, "Menu-driven calculator (4 operations)")
def q2():
    basic = {
        "1": ("Addition", "+", add),
        "2": ("Subtraction", "-", subtract),
        "3": ("Multiplication", "*", multiply),
        "4": ("Division", "/", divide),
    }
    run_calculator(basic)


@question(3, "Extended calculator (%, **, //)")
def q3():
    # Start from the basic operations and add three more; no loop code changes
    extended = {
        "1": ("Addition", "+", add),
        "2": ("Subtraction", "-", subtract),
        "3": ("Multiplication", "*", multiply),
        "4": ("Division", "/", divide),
        "5": ("Modulus", "%", modulus),
        "6": ("Exponentiation", "**", power),
        "7": ("Floor division", "//", floor_divide),
    }
    run_calculator(extended)


# ======================================================================
#  B - DATA HELPER FUNCTIONS
# ======================================================================
@question(4, "Average of a list (handles empty list)")
def q4():
    for data in ([80, 90, 70], []):
        result = average(data)
        if result is None:
            print(data, "-> no average (the list is empty)")
        else:
            print(data, "-> average =", round(result, 2))


@question(5, "Highest, lowest, total, average of marks")
def q5():
    print(mark_statistics([85, 92, 78, 64, 99]))
    print(mark_statistics([]))  # None for an empty list


@question(6, "Separate even and odd lists")
def q6():
    evens, odds = split_even_odd([1, 2, 3, 4, 5, 6, 7, 8, 9])
    print("Evens:", evens)
    print("Odds :", odds)


@question(7, "Product with the highest price")
def q7():
    products = [
        {"name": "Pen", "price": 10},
        {"name": "Laptop", "price": 55000},
        {"name": "Bag", "price": 700},
    ]
    print(most_expensive(products))


@question(8, "Count words in a sentence")
def q8():
    sentence = "  Python   makes functions  easy to learn "
    print(f"'{sentence}' has {count_words(sentence)} words")


@question(9, "Names beginning with a given letter")
def q9():
    names = ["Asha", "Ravi", "Anil", "meena", "Arun"]
    print("Starting with 'a':", names_starting_with(names, "a"))
    print("Starting with 'M':", names_starting_with(names, "M"))


@question(10, "Total income and expenses")
def q10():
    # Positive = money in, negative = money out
    amounts = [5000, -1200, 3000, -450, -800, 1500]
    income, expenses = summarize_transactions(amounts)
    print("Income  :", income)
    print("Expenses:", expenses)
    print("Balance :", income - expenses)


# ======================================================================
#  C - VALIDATION AND MINI PROJECT
# ======================================================================
@question(11, "Validate age within a range")
def q11():
    for age in [25, 17, 60, 61, "twenty", 30.5]:
        status = "valid" if is_valid_age(age) else "invalid"
        print(f"Age {age!r:>10} -> {status} (allowed 18-60)")
    print("Custom range 5-12, age 8:", is_valid_age(8, 5, 12))


@question(12, "Student result program (small functions)")
def q12():
    name, marks = get_student_input()          # 1. input
    total = calculate_total(marks)             # 2. total
    avg = calculate_average(marks)             # 3. average
    grade = calculate_grade(avg)               # 4. grade
    display_result(name, marks, total, avg, grade)  # 5. output


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    """Print all challenges grouped by section."""
    print("\n" + "=" * 54)
    print("     Practical Function-Building Challenges")
    print("=" * 54)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
    """Ask for a challenge number repeatedly and run the matching demo."""
    show_menu()
    while True:
        choice = input("\nChallenge number (m = menu, 0 = exit): ").strip().lower()

        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 12.")
            continue

        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Challenge {number}: {title} ---")
        func()


if __name__ == "__main__":
    main()