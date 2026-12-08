"""
functions_practice.py
"""

# ======================================================================
#  Registry: the @question decorator stores each exercise in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - Defining and Calling Functions", 1, 8),
    ("B - Parameters and Arguments", 9, 18),
    ("C - Return Values", 19, 30),
    ("D - Positional, Keyword & Default Arguments", 31, 38),
    ("E - Scope and Variable Behaviour", 39, 48),
]


def question(number, title):
    """Register a function as exercise `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# Module-level (global) variables used by the scope exercises in section E
site_name = "PythonLab"
visit_counter = 0


# ======================================================================
#  A - DEFINING AND CALLING FUNCTIONS
# ======================================================================
@question(1, "greet() welcome message")
def q1():
    def greet():
        print("Welcome to Python functions!")

    greet()


@question(2, "Display name, course and college")
def q2():
    def show_details():
        print("Name   : Asha")
        print("Course : BCA")
        print("College: ABC College")

    show_details()


@question(3, "Multiplication table of a number")
def q3():
    def table(n):
        for i in range(1, 11):
            print(f"{n} x {i:>2} = {n * i}")

    table(7)


@question(4, "Even numbers between two limits")
def q4():
    def print_evens(low, high):
        for n in range(low, high + 1):  # +1 so the upper limit is included
            if n % 2 == 0:
                print(n, end=" ")
        print()

    print_evens(10, 25)


@question(5, "Display names one by one")
def q5():
    def show_names(names):
        for name in names:
            print(name)

    show_names(["Asha", "Ravi", "Meena"])


@question(6, "Call a function three times")
def q6():
    def square_message(n):
        print(f"Square of {n} is {n * n}")

    square_message(3)
    square_message(8)
    square_message(12)


@question(7, "One function calling another")
def q7():
    def second():
        print("  -> Hello from second()")

    def first():
        print("Inside first(), calling second()...")
        second()  # first() calls second()

    first()


@question(8, "Menu of program operations")
def q8():
    def show_menu():
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

    show_menu()


# ======================================================================
#  B - PARAMETERS AND ARGUMENTS
# ======================================================================
@question(9, "Sum of two numbers")
def q9():
    def add(a, b):
        print(f"{a} + {b} = {a + b}")

    add(15, 27)


@question(10, "Personalized greeting")
def q10():
    def greet(name):
        print(f"Hello, {name}! Nice to meet you.")

    greet("Asha")


@question(11, "Average of three numbers")
def q11():
    def average(a, b, c):
        print("Average:", round((a + b + c) / 3, 2))

    average(80, 90, 70)


@question(12, "Number and a multiplier")
def q12():
    def multiply(number, multiplier):
        print(f"{number} x {multiplier} = {number * multiplier}")

    multiply(6, 4)


@question(13, "Student name and three marks")
def q13():
    def report(name, m1, m2, m3):
        total = m1 + m2 + m3
        print(f"{name}: total = {total}, average = {total / 3:.2f}")

    report("Asha", 85, 90, 78)


@question(14, "Positional arguments")
def q14():
    def intro(name, age):
        print(f"{name} is {age} years old")

    intro("Ravi", 21)  # matched by position: name first, age second


@question(15, "Keyword arguments")
def q15():
    def intro(name, age):
        print(f"{name} is {age} years old")

    intro(age=21, name="Ravi")  # order doesn't matter with keywords


@question(16, "One required, two default arguments")
def q16():
    def profile(name, city="Pune", country="India"):
        print(f"{name} from {city}, {country}")

    profile("Asha")                      # both defaults used
    profile("Ravi", "Delhi")             # city overridden
    profile("Meena", country="Nepal")    # only country overridden


@question(17, "Argument order changes the result")
def q17():
    def divide(a, b):
        return a / b

    print("divide(10, 2) =", divide(10, 2))  # 5.0
    print("divide(2, 10) =", divide(2, 10))  # 0.2 - swapped order, different result


@question(18, "Price and quantity (default 1)")
def q18():
    def total_price(price, quantity=1):
        print(f"Price {price} x {quantity} = {price * quantity}")

    total_price(250)       # quantity defaults to 1
    total_price(250, 4)


# ======================================================================
#  C - RETURN VALUES
# ======================================================================
@question(19, "Square of a number")
def q19():
    def square(n):
        return n * n

    print(square(9))


@question(20, "Cube of a number")
def q20():
    def cube(n):
        return n ** 3

    print(cube(4))


@question(21, "Largest of two numbers")
def q21():
    def largest(a, b):
        return a if a > b else b

    print(largest(14, 9))


@question(22, "Largest of three numbers")
def q22():
    def largest(a, b, c):
        if a >= b and a >= c:
            return a
        if b >= c:
            return b
        return c

    print(largest(12, 45, 30))


@question(23, "Quotient and remainder")
def q23():
    def div_mod(a, b):
        return a // b, a % b  # returns a tuple of two values

    quotient, remainder = div_mod(47, 5)
    print("Quotient:", quotient, "| Remainder:", remainder)


@question(24, "Rectangle area and perimeter")
def q24():
    def rectangle(length, width):
        return length * width, 2 * (length + width)

    area, perimeter = rectangle(8, 5)
    print("Area:", area, "| Perimeter:", perimeter)


@question(25, "Even numbers from a list")
def q25():
    def get_evens(numbers):
        return [n for n in numbers if n % 2 == 0]

    print(get_evens([1, 2, 3, 4, 5, 6, 7, 8]))


@question(26, "Factorial")
def q26():
    def factorial(n):
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result  # factorial(0) is 1 because the loop never runs

    print("5! =", factorial(5))
    print("0! =", factorial(0))


@question(27, "Prime check")
def q27():
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):  # only check up to the square root
            if n % i == 0:
                return False
        return True

    for n in [1, 2, 9, 17, 20, 29]:
        print(n, "->", is_prime(n))


@question(28, "Count vowels in a string")
def q28():
    def count_vowels(text):
        return sum(1 for ch in text.lower() if ch in "aeiou")

    print(count_vowels("Programming Language"))


@question(29, "Student summary dictionary")
def q29():
    def summary(name, marks):
        total = sum(marks)
        return {"name": name, "total": total, "average": round(total / len(marks), 2)}

    print(summary("Asha", [85, 90, 78]))


@question(30, "Squares of a list")
def q30():
    def squares(numbers):
        return [n ** 2 for n in numbers]

    print(squares([1, 2, 3, 4, 5]))


# ======================================================================
#  D - POSITIONAL, KEYWORD AND DEFAULT ARGUMENTS
# ======================================================================
@question(31, "Name, age, city (positional)")
def q31():
    def person(name, age, city):
        print(f"{name}, {age}, lives in {city}")

    person("Asha", 20, "Pune")


@question(32, "Keyword arguments in a different order")
def q32():
    def person(name, age, city):
        print(f"{name}, {age}, lives in {city}")

    person(city="Delhi", name="Ravi", age=22)


@question(33, "Default country argument")
def q33():
    def person(name, country="India"):
        print(f"{name} is from {country}")

    person("Asha")
    person("John", "USA")


@question(34, "Total price (quantity defaults to 1)")
def q34():
    def total(price, quantity=1):
        return price * quantity

    print("One item  :", total(120))
    print("Five items:", total(120, 5))


@question(35, "Discount percentage with a default")
def q35():
    def final_price(price, discount=10):
        return price - price * discount / 100

    print("Default 10% :", final_price(1000))
    print("Custom 25%  :", final_price(1000, 25))


@question(36, "Overriding a default argument")
def q36():
    def greet(name, greeting="Hello"):
        print(f"{greeting}, {name}!")

    greet("Asha")                       # uses the default
    greet("Asha", greeting="Namaste")   # caller overrides it


@question(37, "Required and optional student info")
def q37():
    def student(name, roll_no, grade="Not assigned", hobby=None):
        print(f"Name: {name} | Roll: {roll_no} | Grade: {grade}", end="")
        print(f" | Hobby: {hobby}" if hobby else "")

    student("Asha", 101)
    student("Ravi", 102, "A", "Chess")


@question(38, "None as default for a list")
def q38():
    def add_item(item, items=None):
        if items is None:   # a fresh list is created for EACH call
            items = []
        items.append(item)
        return items

    print(add_item("a"))
    print(add_item("b"))               # not ['a', 'b'] - no shared list
    print(add_item("c", ["x", "y"]))   # supplied list is used
    # Warning: writing items=[] in the signature would reuse ONE list every call


# ======================================================================
#  E - SCOPE AND VARIABLE BEHAVIOUR
# ======================================================================
@question(39, "Access a global variable in a function")
def q39():
    def show():
        print("Global site_name is:", site_name)  # reading needs no keyword

    show()


@question(40, "Local variable is not visible outside")
def q40():
    def make_local():
        secret = 42
        print("Inside function, secret =", secret)

    make_local()
    try:
        print(secret)  # 'secret' only exists inside make_local()
    except NameError as err:
        print("NameError:", err)


@question(41, "Local variable shadows a global")
def q41():
    def show():
        site_name = "LocalName"  # new local variable; the global is untouched
        print("Inside function:", site_name)

    show()
    print("Outside function:", site_name)  # global value is unchanged


@question(42, "global keyword updates a counter")
def q42():
    def visit():
        global visit_counter  # needed to REASSIGN a global variable
        visit_counter += 1

    visit()
    visit()
    visit()
    print("visit_counter =", visit_counter)


@question(43, "Nested function reads enclosing variable")
def q43():
    def outer():
        message = "Hello from outer"

        def inner():
            print(message)  # found in the enclosing scope

        inner()

    outer()


@question(44, "nonlocal updates enclosing variable")
def q44():
    def outer():
        count = 0

        def inner():
            nonlocal count  # refer to outer's count, not a new local
            count += 1

        inner()
        inner()
        print("count in outer =", count)  # 2

    outer()


@question(45, "Function modifies a passed list")
def q45():
    def add_item(items):
        items.append("new")  # lists are mutable, so the caller's list changes

    data = ["a", "b"]
    add_item(data)
    print("After call:", data)


@question(46, "Reassigning a parameter")
def q46():
    def reassign(items):
        items = ["completely", "different"]  # rebinds the local name only
        print("Inside function:", items)

    data = ["a", "b"]
    reassign(data)
    print("Caller's list  :", data)  # unchanged


@question(47, "Return a new list, don't modify input")
def q47():
    def with_added(items, new_item):
        result = items.copy()  # work on a copy
        result.append(new_item)
        return result

    original = [1, 2, 3]
    updated = with_added(original, 4)
    print("Original:", original)
    print("Updated :", updated)


@question(48, "LEGB name lookup")
def q48():
    # Python searches: Local -> Enclosing -> Global -> Built-in
    x = "enclosing x (q48's local)"

    def inner():
        y = "local y"
        print("Local     :", y)
        print("Enclosing :", x)
        print("Global    :", site_name)
        print("Built-in  :", len([1, 2, 3]), "(from the built-in len)")

    inner()


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    """Print all questions grouped by section."""
    print("\n" + "=" * 54)
    print("        Python Functions Practice")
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
            print("Please enter a number from 1 to 48.")
            continue

        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Q{number}: {title} ---")
        func()


if __name__ == "__main__":
    main()