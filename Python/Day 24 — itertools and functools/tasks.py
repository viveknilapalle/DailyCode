"""
itertools_functools_projects.py
-------------------------------
Ten mini projects using itertools and functools.

   1. Infinite sequence explorer      6. Student grouping with groupby
   2. Circular turn manager           7. Product configuration generator
   3. Nested list flattener           8. Team and match generator
   4. Conditional iterator processor  9. Cached Fibonacci calculator
   5. Running account balance        10. Function utility toolkit

Every project is interactive. Press Enter to accept the default shown in the
prompt. Run the file, type a task number (1-10), 'm' for the menu, or 0 to quit.
Needs Python 3.8 or newer.
"""

import ast
import math
import operator
import time
from decimal import Decimal, InvalidOperation
from functools import lru_cache, partial, reduce, singledispatch, wraps
from itertools import (accumulate, chain, combinations, count, cycle, dropwhile,
                       filterfalse, groupby, islice, permutations, product, takewhile)

# ======================================================================
#  Registry: the @question decorator stores each task in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [("Mini Projects", 1, 10)]


def question(number, title):
    """Register a function as task `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  INPUT HELPERS
# ======================================================================
def parse_number(text):
    """Return an int when possible, otherwise a finite float. Raises ValueError."""
    text = text.strip()
    try:
        return int(text)
    except ValueError:
        pass
    value = float(text)
    if not math.isfinite(value):
        raise ValueError("not finite")
    return value


def ask_number(prompt, default=None):
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        try:
            return parse_number(text)
        except ValueError:
            print(f"  '{text}' is not a valid number.")


def ask_int(prompt, low=None, high=None, default=None):
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        try:
            number = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number.")
            continue
        if low is not None and number < low:
            print(f"  The number must be at least {low}.")
        elif high is not None and number > high:
            print(f"  The number must be at most {high}.")
        else:
            return number


def parse_list(text):
    """Split a comma-separated line into non-empty stripped items."""
    return [item.strip() for item in text.split(",") if item.strip()]


def ask_numbers(prompt, default):
    """Ask for a list of numbers (space or comma separated); Enter = default."""
    while True:
        text = input(prompt).strip()
        if not text:
            return list(default)
        try:
            return [parse_number(token) for token in text.replace(",", " ").split()]
        except ValueError as err:
            print("  Please enter numbers only:", err)


def tidy(value):
    """Hide floating-point noise (0.30000000000000004 -> 0.3)."""
    if isinstance(value, float):
        value = round(value, 10)
        return int(value) if value == int(value) else value
    return value


# ======================================================================
#  TASK 1 - INFINITE SEQUENCE EXPLORER
# ======================================================================
@question(1, "Infinite sequence explorer")
def task1():
    start = ask_number("Starting value (Enter = 10): ", default=10)
    step = ask_number("Step (Enter = 5): ", default=5)
    amount = ask_int("How many values to show (1-100, Enter = 8): ", 1, 100, default=8)

    counter = count(start, step)                    # an endless iterator: nothing is computed yet
    first = list(islice(counter, amount))           # islice(iterator, n) takes only n values
    print(f"\ncount({start}, {step}) -> first {amount} values:")
    print(" ", [tidy(v) for v in first])
    if any(isinstance(v, float) for v in first) and first != [tidy(v) for v in first]:
        print("  Raw values carry tiny float errors, for example:", first[:4])

    more = list(islice(counter, 3))                 # the same iterator carries on where it stopped
    print("\nThe iterator is consumed as you use it. The next 3 values from the SAME counter:")
    print(" ", [tidy(v) for v in more])
    print("Without islice(), looping over count() would never stop.")


# ======================================================================
#  TASK 2 - CIRCULAR TURN MANAGER
# ======================================================================
@question(2, "Circular turn manager")
def task2():
    text = input("Players, separated by commas (Enter = Asha, Ravi, Meena; type 'none' for an empty list): ").strip()
    players = [] if text.lower() == "none" else parse_list(text) or ["Asha", "Ravi", "Meena"]
    if not players:
        print("There are no players, so there are no turns to manage.")
        print("(cycle([]) yields nothing, so we check for an empty list first.)")
        return
    turns = ask_int("Number of turns to display (1-60, Enter = 10): ", 1, 60, default=10)
    print(f"\nPlayers: {players}\n")
    for number, player in enumerate(islice(cycle(players), turns), start=1):
        round_number = (number - 1) // len(players) + 1
        print(f"Turn {number:>2} (round {round_number}): {player}")


# ======================================================================
#  TASK 3 - NESTED LIST FLATTENER
# ======================================================================
def noisy_lists():
    """Generator that announces each list it produces."""
    for number in (1, 2, 3):
        print(f"    [generator makes list {number}]")
        yield [number, number * 10]


@question(3, "Nested list flattener")
def task3():
    default = [[1, 2, 3], [4, 5], [6], [], [7, 8, 9]]
    while True:
        text = input(f"Nested list (Enter = {default}): ").strip()
        if not text:
            nested = default
            break
        try:
            nested = ast.literal_eval(text)
        except (ValueError, SyntaxError):
            print("  Please type a valid Python list, e.g. [[1, 2], [3], [4, 5]]")
            continue
        if isinstance(nested, (list, tuple)) and all(isinstance(inner, (list, tuple)) for inner in nested):
            break
        print("  Every item must itself be a list, e.g. [[1, 2], [3], [4, 5]]")

    flat = chain.from_iterable(nested)               # a lazy iterator, nothing is copied yet
    print("\nNested   :", nested)
    print("Flattened:", list(flat))
    print("Same with chain(*nested):", list(chain(*nested)))

    print("""
Why chain.from_iterable() is useful
  - It takes ONE iterable of iterables, so you do not unpack with *.
  - It is lazy: each inner list is requested only when needed, so it works with generators
    and very large or even endless sources, using almost no extra memory.
  - chain(*source) must unpack ALL of the source first. Compare:""")
    print("  chain(*noisy_lists()) - take one value:")
    print("    first value:", next(chain(*noisy_lists())))
    print("  chain.from_iterable(noisy_lists()) - take one value:")
    print("    first value:", next(chain.from_iterable(noisy_lists())))
    print("  Strings warn you: chain.from_iterable(['ab', 'cd']) ->", list(chain.from_iterable(["ab", "cd"])))


# ======================================================================
#  TASK 4 - CONDITIONAL ITERATOR PROCESSOR
# ======================================================================
@question(4, "takewhile, dropwhile and filterfalse")
def task4():
    numbers = ask_numbers("Numbers (Enter = 2 4 6 7 8 10 3 12): ", [2, 4, 6, 7, 8, 10, 3, 12])
    limit = ask_number("Condition is 'value < limit'. Limit (Enter = 7): ", default=7)

    def passes(value):
        return value < limit

    print(f"\nSequence : {numbers}")
    print(f"Condition: value < {limit}\n")
    print("takewhile  (keep going until the condition FAILS once):", list(takewhile(passes, numbers)))
    print("dropwhile  (skip while true, then keep EVERYTHING left):", list(dropwhile(passes, numbers)))
    print("filterfalse(keep every value that FAILS the condition) :", list(filterfalse(passes, numbers)))
    print("""
Notice the values after the first failure. dropwhile() keeps all of them, even ones that
pass the condition again. filterfalse() checks every value separately and drops those.""")


# ======================================================================
#  TASK 5 - RUNNING ACCOUNT BALANCE
# ======================================================================
def ask_money_list(prompt, default):
    while True:
        text = input(prompt).strip()
        if not text:
            return [Decimal(x) for x in default]
        try:
            values = [Decimal(token) for token in text.replace(",", " ").split()]
        except InvalidOperation:
            print("  Please enter numbers only, e.g. 500 -200 75.50")
            continue
        if any(not v.is_finite() for v in values):
            print("  Please enter finite numbers only.")
            continue
        return values


@question(5, "Running account balance")
def task5():
    while True:
        text = input("Starting balance (Enter = 1000): ").strip() or "1000"
        try:
            start = Decimal(text)
            if start.is_finite():
                break
        except InvalidOperation:
            pass
        print("  Please enter a valid amount.")
    transactions = ask_money_list("Transactions (+ deposit, - withdrawal; Enter = 500 -200 -1500 300 -100): ",
                                  ["500", "-200", "-1500", "300", "-100"])
    if not transactions:
        print("No transactions entered.")
        return
    balances = list(accumulate(transactions, operator.add, initial=start))      # initial= needs Python 3.8

    print(f"\n{'#':>3}  {'Type':<11}{'Amount':>12}{'Balance':>14}")
    print(f"{'':>3}  {'Opening':<11}{'':>12}{balances[0]:>14,.2f}")
    for number, (amount, balance) in enumerate(zip(transactions, balances[1:]), start=1):
        kind = "Deposit" if amount > 0 else "Withdrawal" if amount < 0 else "No change"
        flag = "  <- OVERDRAWN" if balance < 0 else ""
        print(f"{number:>3}  {kind:<11}{amount:>12,.2f}{balance:>14,.2f}{flag}")
    print(f"\nFinal balance: {balances[-1]:,.2f} | lowest balance: {min(balances):,.2f}")


# ======================================================================
#  TASK 6 - STUDENT GROUPING WITH GROUPBY
# ======================================================================
@question(6, "Student grouping with groupby")
def task6():
    students = [("Asha", "Physics"), ("Ravi", "Maths"), ("Meena", "Physics"), ("John", "Chemistry"),
                ("Priya", "Maths"), ("Omar", "Chemistry"), ("Zoya", "Physics"), ("Kiran", "Biology")]
    extra = input("Add students as Name:Department, comma separated (Enter = none): ").strip()
    for item in parse_list(extra):
        name, separator, department = item.partition(":")
        if separator and name.strip() and department.strip():
            students.append((name.strip(), department.strip()))
        else:
            print(f"  Skipped '{item}' (use Name:Department)")

    unsorted_groups = [key for key, _ in groupby(students, key=operator.itemgetter(1))]
    print("\nWithout sorting, groupby makes a new group every time the key changes:")
    print(" ", unsorted_groups)

    ordered = sorted(students, key=operator.itemgetter(1, 0))        # sort by department, then name
    print("\nAfter sorting by department:")
    for department, members in groupby(ordered, key=operator.itemgetter(1)):
        names = [name for name, _ in members]                         # each group is only valid until the next step
        print(f"  {department:<10}({len(names)}): {', '.join(names)}")


# ======================================================================
#  TASK 7 - PRODUCT CONFIGURATION GENERATOR
# ======================================================================
@question(7, "Product configuration generator")
def task7():
    colors = parse_list(input("Colors (Enter = Red, Blue, Black): ")) or ["Red", "Blue", "Black"]
    sizes = parse_list(input("Sizes (Enter = S, M, L): ")) or ["S", "M", "L"]
    materials = parse_list(input("Materials (Enter = Cotton, Polyester): ")) or ["Cotton", "Polyester"]

    configurations = list(product(colors, sizes, materials))
    print(f"\nAll configurations (colour, size, material):")
    for number, (color, size, material) in enumerate(configurations[:60], start=1):
        print(f"  {number:>3}. {color} / {size} / {material}")
    if len(configurations) > 60:
        print(f"  ... and {len(configurations) - 60} more")
    expected = math.prod(len(options) for options in (colors, sizes, materials))
    print(f"\nTotal: {len(configurations)} = {len(colors)} x {len(sizes)} x {len(materials)}"
          f"  (check: {expected})")


# ======================================================================
#  TASK 8 - TEAM AND MATCH GENERATOR
# ======================================================================
@question(8, "Team and match generator")
def task8():
    text = input("Players, comma separated (2-10, Enter = Asha, Ravi, Meena, John): ")
    players = list(dict.fromkeys(parse_list(text) or ["Asha", "Ravi", "Meena", "John"]))   # remove duplicates
    if not 2 <= len(players) <= 10:
        print("Please enter between 2 and 10 different players.")
        return
    teams = list(combinations(players, 2))
    ordered = list(permutations(players, 2))

    print(f"\nPlayers: {players}")
    print(f"\ncombinations(players, 2) -> {len(teams)} possible teams (order does not matter)")
    for pair in teams:
        print("  ", " & ".join(pair))
    print(f"\npermutations(players, 2) -> {len(ordered)} ordered pairs (order matters, e.g. captain then vice-captain)")
    for pair in ordered:
        print("  ", " -> ".join(pair))
    if len(players) <= 4:
        print(f"\nAll {math.factorial(len(players))} full line-ups: ")
        for lineup in permutations(players):
            print("  ", ", ".join(lineup))

    print(f"""
Difference
  A team {{A, B}} is the same team as {{B, A}}, so combinations counts it once: C({len(players)}, 2) = {math.comb(len(players), 2)}.
  An ordered pair (A, B) differs from (B, A), so permutations counts both: P({len(players)}, 2) = {math.perm(len(players), 2)}.
  Here permutations gives exactly 2 x as many results as combinations.""")


# ======================================================================
#  TASK 9 - CACHED FIBONACCI CALCULATOR
# ======================================================================
@lru_cache(maxsize=None)
def fib(n):
    """Recursive Fibonacci; lru_cache stores each result so it is computed once."""
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def plain_fib(n, counter):
    counter[0] += 1
    return n if n < 2 else plain_fib(n - 1, counter) + plain_fib(n - 2, counter)


@question(9, "Cached Fibonacci calculator")
def task9():
    n = ask_int("Which Fibonacci number? (0-500, Enter = 300): ", 0, 500, default=300)
    fib.cache_clear()
    print(f"\nCache at start : {fib.cache_info()}")
    value = fib(n)
    print(f"fib({n}) = {value}")
    print(f"After first call: {fib.cache_info()}")
    fib(n)
    print(f"Same call again : {fib.cache_info()}   <- one more hit, no new work")
    fib(n // 2)
    print(f"A smaller value : {fib.cache_info()}   <- already cached by the first call")

    fib.cache_clear()
    print(f"\nAfter cache_clear(): {fib.cache_info()}")
    fib(10)
    print(f"After fib(10)      : {fib.cache_info()}")
    fib.cache_clear()

    calls = [0]
    started = time.perf_counter()
    plain_fib(25, calls)
    plain_time = time.perf_counter() - started
    started = time.perf_counter()
    fib(25)
    cached_time = time.perf_counter() - started
    print(f"\nfib(25) without a cache: {calls[0]:,} function calls, {plain_time * 1000:.1f} ms")
    print(f"fib(25) with lru_cache : {fib.cache_info().misses} calls, {cached_time * 1000:.3f} ms")
    fib.cache_clear()


# ======================================================================
#  TASK 10 - FUNCTION UTILITY TOOLKIT
# ======================================================================
def power(base, exponent):
    """Raise base to exponent."""
    return base ** exponent


def log_calls(func):
    """Decorator that prints each call and keeps the original function's metadata."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"    calling {func.__name__}{args}")
        return func(*args, **kwargs)
    return wrapper


def log_calls_without_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@log_calls
def add(a, b):
    """Add two numbers."""
    return a + b


@log_calls_without_wraps
def add_plain(a, b):
    """Add two numbers."""
    return a + b


@singledispatch
def describe(value):
    return f"object of type {type(value).__name__}: {value!r}"


@describe.register
def _(value: bool):
    return f"boolean {value}"


@describe.register
def _(value: int):
    return f"integer {value} ({'even' if value % 2 == 0 else 'odd'})"


@describe.register
def _(value: float):
    return f"float {value:.3f}"


@describe.register
def _(value: str):
    return f"string of {len(value)} characters: {value!r}"


@describe.register
def _(value: list):
    return f"list of {len(value)} items: {[describe(item) for item in value[:3]]}{' ...' if len(value) > 3 else ''}"


@describe.register
def _(value: dict):
    return f"dictionary with keys {sorted(map(str, value))}"


@question(10, "Function utility toolkit")
def task10():
    numbers = ask_numbers("Numbers for the demos (Enter = 3 1 4 1 5): ", [3, 1, 4, 1, 5])

    print("\n1) partial(): a function with some arguments fixed in advance")
    square, cube = partial(power, exponent=2), partial(power, exponent=3)
    print(f"   square = partial(power, exponent=2) -> {[tidy(square(n)) for n in numbers]}")
    print(f"   cube   = partial(power, exponent=3) -> {[tidy(cube(n)) for n in numbers]}")
    binary = partial(int, base=2)
    print(f"   binary = partial(int, base=2): binary('1010') = {binary('1010')}")
    print(f"   details: func={square.func.__name__}, keywords={square.keywords}")

    print("\n2) wraps(): a decorator that keeps the original name and docstring")
    print("   result:", add(2, 3))
    print(f"   with @wraps    : name={add.__name__!r}, doc={add.__doc__!r}")
    print(f"   without @wraps : name={add_plain.__name__!r}, doc={add_plain.__doc__!r}   <- metadata lost")
    print(f"   original function is still reachable: add.__wrapped__ is the undecorated function -> {add.__wrapped__(1, 1)}")

    print("\n3) singledispatch(): one function name, different behaviour per type")
    for value in (7, 3.14159, "hello", True, numbers, {"b": 1, "a": 2}, None):
        print("  ", describe(value))

    print("\n4) reduce(): fold a sequence into one value")
    print(f"   sum      : {tidy(reduce(operator.add, numbers))}")
    print(f"   product  : {tidy(reduce(operator.mul, numbers))}")
    print(f"   largest  : {tidy(reduce(lambda a, b: a if a > b else b, numbers))}")
    print(f"   with a start value (10): {tidy(reduce(operator.add, numbers, 10))}")
    print(f"   as a string: {reduce(lambda text, n: text + str(tidy(n)), numbers, '')!r}")
    try:
        reduce(operator.add, [])
    except TypeError as err:
        print("   empty list with no start value ->", err)
    print("   empty list with a start value  ->", reduce(operator.add, [], 0))


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 54)
    print("      itertools & functools Mini Projects")
    print("=" * 54)
    for _, start, end in SECTIONS:
        print()
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
    show_menu()
    while True:
        choice = input("\nTask number (m = menu, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 10.")
            continue
        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Task {number}: {title} ---")
        try:
            func()
        except (KeyboardInterrupt, EOFError):
            print("\n(Task cancelled.)")


if __name__ == "__main__":
    main()