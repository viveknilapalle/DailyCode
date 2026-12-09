"""
args_kwargs_practice.py
-----------------------
36 practice exercises on:
  A - *args
  B - **kwargs
  C - Argument unpacking (* and **)
  D - Lambda expressions (with sorted, map, filter)
  E - Docstrings and parameter kinds

How to use: run the file, type a question number (1-36) and press Enter.
Type 'm' to show the menu again, or 0 to quit.
Note: Q32-Q34 use the "/" syntax, which needs Python 3.8 or newer.
"""

import pydoc

# ======================================================================
#  Registry: the @question decorator stores each exercise in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - *args", 1, 8),
    ("B - **kwargs", 9, 15),
    ("C - Argument Unpacking", 16, 22),
    ("D - Lambda Expressions", 23, 30),
    ("E - Docstrings & Parameter Kinds", 31, 36),
]


def question(number, title):
    """Register a function as exercise `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  A - *args  (collects extra positional arguments into a tuple)
# ======================================================================
@question(1, "Sum of any number of integers")
def q1():
    def total(*numbers):
        return sum(numbers)

    print(total(1, 2, 3))
    print(total(10, 20, 30, 40, 50))
    print(total())  # no arguments -> 0


@question(2, "Average of any number of values")
def q2():
    def average(*values):
        if not values:  # nothing supplied
            return None
        return sum(values) / len(values)

    print(average(10, 20, 30))
    print(average())  # None


@question(3, "Largest of the supplied numbers")
def q3():
    def largest(*numbers):
        if not numbers:
            return None
        return max(numbers)

    print(largest(4, 17, 9, 25, 3))
    print(largest())


@question(4, "Count even arguments")
def q4():
    def count_even(*numbers):
        return sum(1 for n in numbers if n % 2 == 0)

    print(count_even(1, 2, 3, 4, 5, 6))  # 3


@question(5, "Student name followed by marks")
def q5():
    def total_marks(name, *marks):
        total = sum(marks)
        print(f"{name} scored {total} in {len(marks)} subjects")
        return total

    total_marks("Asha", 85, 90, 78)
    total_marks("Ravi", 60, 70)


@question(6, "Join strings with a separator")
def q6():
    def join_all(separator, *words):
        return separator.join(words)

    print(join_all("-", "python", "is", "fun"))
    print(join_all(", ", "red", "green", "blue"))


@question(7, "Product of all numeric arguments")
def q7():
    def product(*numbers):
        result = 1
        for n in numbers:
            result *= n
        return result

    print(product(2, 3, 4))  # 24
    print(product())         # 1 (empty product)


@question(8, "Category summary of products")
def q8():
    def category_summary(category, *products):
        listing = ", ".join(products) if products else "no products"
        return f"{category} ({len(products)} items): {listing}"

    print(category_summary("Stationery", "Pen", "Notebook", "Eraser"))
    print(category_summary("Toys"))


# ======================================================================
#  B - **kwargs  (collects extra keyword arguments into a dictionary)
# ======================================================================
@question(9, "Display student details")
def q9():
    def show_details(**details):
        for key, value in details.items():
            print(f"{key}: {value}")

    show_details(name="Asha", roll=101, course="BCA")


@question(10, "Name plus optional details")
def q10():
    def person(name, **extra):
        print("Name:", name)
        for key, value in extra.items():
            print(f"  {key}: {value}")

    person("Asha")
    person("Ravi", age=21, city="Delhi", course="MCA")


@question(11, "Count numeric keyword values")
def q11():
    def count_numeric(**kwargs):
        # bool is a subclass of int, so exclude it explicitly
        return sum(1 for v in kwargs.values()
                   if isinstance(v, (int, float)) and not isinstance(v, bool))

    print(count_numeric(age=20, name="Asha", marks=88.5, active=True))  # 2


@question(12, "Formatted product description")
def q12():
    def describe(name, **info):
        text = f"Product: {name}"
        for key, value in info.items():
            text += f" | {key.capitalize()}: {value}"
        return text

    print(describe("Laptop", price=55000, brand="Dell", warranty="2 years"))


@question(13, "Check a required key exists")
def q13():
    def has_key(required, **kwargs):
        return required in kwargs

    print(has_key("email", name="Asha", email="a@x.com"))  # True
    print(has_key("email", name="Asha"))                   # False


@question(14, "Employee details as a dictionary")
def q14():
    def make_employee(**details):
        return dict(details)  # kwargs is already a dict; copy it for safety

    emp = make_employee(name="Meena", id=7, department="IT", salary=60000)
    print(emp)


@question(15, "Show only truthy options")
def q15():
    def show_enabled(**options):
        for key, value in options.items():
            if value:  # skips False, 0, "", None, empty containers
                print(f"{key} = {value}")

    show_enabled(debug=False, verbose=True, retries=3, timeout=0, log_file="app.log", tags=[])


# ======================================================================
#  C - ARGUMENT UNPACKING  (* spreads a list, ** spreads a dictionary)
# ======================================================================
@question(16, "Unpack a list with *")
def q16():
    def add3(a, b, c):
        return a + b + c

    nums = [10, 20, 30]
    print(add3(*nums))  # same as add3(10, 20, 30)


@question(17, "Unpack a dictionary with **")
def q17():
    def show_student(name, age, course):
        print(f"{name}, {age}, {course}")

    student = {"name": "Asha", "age": 20, "course": "BCA"}
    show_student(**student)  # keys must match parameter names


@question(18, "Delegate calculation using unpacking")
def q18():
    def average(a, b, c):
        return (a + b + c) / 3

    def report(marks):
        return round(average(*marks), 2)  # unpack the list for average()

    print(report([80, 90, 70]))


@question(19, "Positional + *list + **dict in one call")
def q19():
    def show(first, second, third, *, city, country):
        print(first, second, third, city, country)

    extra = [2, 3]
    options = {"city": "Pune", "country": "India"}
    show(1, *extra, **options)


@question(20, "Forward *args to another function")
def q20():
    def add_all(*numbers):
        return sum(numbers)

    def wrapper(*args):
        print("wrapper received:", args)
        return add_all(*args)  # pass them along

    print("Result:", wrapper(1, 2, 3, 4))


@question(21, "Forward **kwargs to another function")
def q21():
    def greet(name, greeting="Hello"):
        return f"{greeting}, {name}!"

    def wrapper(**kwargs):
        print("wrapper received:", kwargs)
        return greet(**kwargs)

    print(wrapper(name="Asha", greeting="Namaste"))


@question(22, "Two lists unpacked into four parameters")
def q22():
    def show(a, b, c, d):
        print(a, b, c, d)

    first = [1, 2]
    second = [3, 4]
    show(*first, *second)  # several * unpackings in one call


# ======================================================================
#  D - LAMBDA EXPRESSIONS  (small anonymous functions)
# ======================================================================
@question(23, "Lambda: square")
def q23():
    square = lambda x: x ** 2
    print(square(7))


@question(24, "Lambda: positive, negative or zero")
def q24():
    sign = lambda n: "Positive" if n > 0 else ("Negative" if n < 0 else "Zero")
    for n in (5, -3, 0):
        print(n, "->", sign(n))


@question(25, "Sort tuples by second element")
def q25():
    pairs = [("a", 3), ("b", 1), ("c", 2)]
    print(sorted(pairs, key=lambda t: t[1]))


@question(26, "map(): Celsius to Fahrenheit")
def q26():
    celsius = [0, 25, 37, 100]
    print(list(map(lambda c: c * 9 / 5 + 32, celsius)))  # map is lazy, so wrap in list()


@question(27, "filter(): divisible by five")
def q27():
    nums = [5, 12, 15, 22, 25, 30, 41]
    print(list(filter(lambda n: n % 5 == 0, nums)))


@question(28, "Sort names by length")
def q28():
    names = ["Meenakshi", "Ravi", "Asha", "Priyanka"]
    print(sorted(names, key=lambda n: len(n)))


@question(29, "map(): strings to uppercase")
def q29():
    words = ["python", "is", "fun"]
    print(list(map(str.upper, words)))  # a method works as the function; a lambda would too


@question(30, "filter(): words longer than five")
def q30():
    words = ["python", "code", "programming", "list", "lambda"]
    print(list(filter(lambda w: len(w) > 5, words)))


# ======================================================================
#  E - DOCSTRINGS AND PARAMETER KINDS
# ======================================================================
@question(31, "Area of a circle (with docstring)")
def q31():
    import math

    def circle_area(radius):
        """Return the area of a circle with the given radius."""
        return math.pi * radius ** 2

    print("Docstring:", circle_area.__doc__)
    print("Area:", round(circle_area(5), 2))


@question(32, "Positional-only parameters")
def q32():
    def add(a, b, /):  # everything before "/" must be passed by position
        return a + b

    print(add(3, 4))
    try:
        add(a=3, b=4)
    except TypeError as err:
        print("TypeError:", err)


@question(33, "Keyword-only parameters")
def q33():
    def make_user(*, name, role="guest"):  # everything after "*" needs a keyword
        return f"{name} ({role})"

    print(make_user(name="Asha", role="admin"))
    try:
        make_user("Asha")
    except TypeError as err:
        print("TypeError:", err)


@question(34, "All three parameter kinds together")
def q34():
    def order(item, qty, /, price, *, discount=0):
        """item, qty: positional-only | price: either way | discount: keyword-only."""
        return qty * price * (1 - discount / 100)

    print(order("pen", 10, 5))                      # 50.0
    print(order("pen", 10, price=5, discount=10))   # 45.0


@question(35, "help() on a function")
def q35():
    def square(n):
        """Return the square of n."""
        return n * n

    # In the interactive shell you would type help(square). Here we render the
    # same text with pydoc so it prints directly instead of opening a pager.
    print(pydoc.render_doc(square, renderer=pydoc.plaintext))


@question(36, "Docstring with params, return, exception")
def q36():
    def divide(a, b):
        """
        Divide one number by another.

        Parameters:
            a (float): The dividend.
            b (float): The divisor. Must not be zero.

        Returns:
            float: The result of a / b.

        Raises:
            ZeroDivisionError: If b is zero.
        """
        if b == 0:
            raise ZeroDivisionError("b must not be zero")
        return a / b

    print(divide.__doc__)
    print("divide(10, 4) =", divide(10, 4))
    try:
        divide(1, 0)
    except ZeroDivisionError as err:
        print("Raised:", err)


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    """Print all questions grouped by section."""
    print("\n" + "=" * 54)
    print("   *args, **kwargs, Lambda & Docstrings Practice")
    print("=" * 54)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
    """Ask for a question number repeatedly and run the matching exercise."""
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
            print("Please enter a number from 1 to 36.")
            continue

        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Q{number}: {title} ---")
        func()


if __name__ == "__main__":
    main()