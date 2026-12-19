"""
itertools_functools_practice.py
-------------------------------
45 practice demos on the itertools and functools modules.

  Beginner      (Q1-15)
  Intermediate  (Q16-30)
  Advanced      (Q31-45)

"""

import itertools
import math
import operator
import time
from collections import deque
from decimal import Decimal
from functools import cached_property, cmp_to_key, lru_cache, partial, reduce, singledispatch, total_ordering, wraps
from itertools import (accumulate, chain, combinations, combinations_with_replacement, compress, count, cycle,
                       dropwhile, filterfalse, groupby, islice, permutations, product, repeat, starmap, takewhile,
                       tee, zip_longest)

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("Beginner", 1, 15),
    ("Intermediate", 16, 30),
    ("Advanced", 31, 45),
]


def question(number, title):
    """Register a function as demo `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  HELPERS
# ======================================================================
def ask_numbers(prompt, default):
    """Ask for whole numbers separated by spaces/commas; Enter = default."""
    while True:
        text = input(prompt).strip()
        if not text:
            return list(default)
        try:
            return [int(token) for token in text.replace(",", " ").split()]
        except ValueError:
            print("  Please enter whole numbers only.")


def ask_words(prompt, default):
    text = input(prompt).strip()
    words = [w for w in text.replace(",", " ").split() if w]
    return words or list(default)


try:                                         # itertools.pairwise exists from Python 3.10
    from itertools import pairwise
except ImportError:
    def pairwise(iterable):
        first, second = tee(iterable)
        next(second, None)
        return zip(first, second)


# ======================================================================
#  BEGINNER
# ======================================================================
@question(1, "Create an iterator and use next()")
def q1():
    numbers = [10, 20, 30]
    iterator = iter(numbers)                  # a list is ITERABLE; iter() makes an ITERATOR from it
    print("type of the list    :", type(numbers).__name__)
    print("type of the iterator:", type(iterator).__name__)
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))


@question(2, "What happens when an iterator is exhausted")
def q2():
    iterator = iter(["a", "b"])
    print(next(iterator), next(iterator))
    try:
        next(iterator)
    except StopIteration:
        print("A third next() raises StopIteration: the iterator is exhausted.")
    print("next() with a default value:", next(iterator, "no more items"))
    print("A for loop over it now does nothing:", [item for item in iterator])
    items = ["a", "b"]
    print("A list is reusable:", list(items), list(items), "| an iterator is single-use.")


@question(3, "First ten integers with count()")
def q3():
    print("count() starts at 0:", list(islice(count(), 10)))
    print("count(1)           :", list(islice(count(1), 10)))


@question(4, "count() with a start and a step")
def q4():
    print("count(100, 5)  :", list(islice(count(100, 5), 6)))
    print("count(10, -3)  :", list(islice(count(10, -3), 6)))
    print("count(0, 0.5)  :", list(islice(count(0, 0.5), 6)))


@question(5, "Repeat three colors with cycle()")
def q5():
    colors = cycle(["red", "green", "blue"])
    print(list(islice(colors, 8)))
    print("cycle() never ends, so always limit it with islice().")


@question(6, "Repeat a message with repeat()")
def q6():
    for line in repeat("Practice makes perfect!", 5):
        print(line)
    print("repeat() as a constant argument:", list(map(pow, [1, 2, 3, 4], repeat(2))))


@question(7, "Combine three lists with chain()")
def q7():
    print(list(chain([1, 2], [3, 4], [5, 6])))
    print(list(chain("ab", ("c", "d"), range(2))), "<- any iterables work")


@question(8, "Flatten with chain.from_iterable()")
def q8():
    nested = [[1, 2, 3], [4], [], [5, 6]]
    print("Nested   :", nested)
    print("Flattened:", list(chain.from_iterable(nested)))


@question(9, "First five values of count() with islice()")
def q9():
    print("islice(count(), 5)             :", list(islice(count(), 5)))
    print("islice(count(100, 10), 5)      :", list(islice(count(100, 10), 5)))
    print("islice(count(), 2, 10, 3)      :", list(islice(count(), 2, 10, 3)), "(start, stop, step)")


@question(10, "takewhile(): values until a condition fails")
def q10():
    data = [1, 3, 4, 6, 2, 1]
    print("Data:", data)
    print("takewhile(x < 5):", list(takewhile(lambda x: x < 5, data)), "<- stops at the first 6; later values are ignored")


@question(11, "dropwhile(): skip the initial matches")
def q11():
    data = [1, 3, 4, 6, 2, 1]
    print("Data:", data)
    print("dropwhile(x < 5):", list(dropwhile(lambda x: x < 5, data)), "<- everything from the first failure on")


@question(12, "filterfalse(): select odd numbers")
def q12():
    numbers = range(1, 11)
    print("Even test fails for odd numbers:", list(filterfalse(lambda n: n % 2 == 0, numbers)))
    print("Same with filter()             :", list(filter(lambda n: n % 2 == 1, numbers)))


@question(13, "compress(): select values with Booleans")
def q13():
    letters = "ABCDEF"
    print(list(compress(letters, [1, 0, 1, 0, 0, 1])))
    scores = [45, 88, 62, 91, 30]
    passed = [s >= 50 for s in scores]
    print("Scores:", scores, "| pass flags:", passed)
    print("Passing scores:", list(compress(scores, passed)))
    print("Names of passing students:", list(compress(["Asha", "Ravi", "Meena", "John", "Omar"], passed)))


@question(14, "starmap(): powers from pairs")
def q14():
    pairs = [(2, 3), (3, 2), (10, 3), (5, 0)]
    print("Pairs  :", pairs)
    print("Powers :", list(starmap(pow, pairs)), "<- each tuple is unpacked into pow(base, exponent)")
    print("map() would need two lists:", list(map(pow, [2, 3, 10, 5], [3, 2, 3, 0])))


@question(15, "accumulate(): cumulative sums")
def q15():
    numbers = [3, 1, 4, 1, 5, 9]
    print("Numbers:", numbers)
    print("Running sums:", list(accumulate(numbers)))
    print("With initial=100:", list(accumulate(numbers, initial=100)))


# ======================================================================
#  INTERMEDIATE
# ======================================================================
@question(16, "Cumulative products with accumulate()")
def q16():
    print("Running products of 1..7 (these are factorials):", list(accumulate(range(1, 8), operator.mul)))
    print("Running product of [2, 3, 4, 5]:", list(accumulate([2, 3, 4, 5], operator.mul)))


@question(17, "Running maximum with accumulate()")
def q17():
    readings = [3, 7, 2, 9, 4, 9, 12, 1]
    print("Readings    :", readings)
    print("Running max :", list(accumulate(readings, max)))
    print("Running min :", list(accumulate(readings, min)))
    print("Custom func :", list(accumulate(readings, lambda best, new: new if new > best else best)))


@question(18, "pairwise(): differences between measurements")
def q18():
    temperatures = [20, 22, 21, 25, 24]
    print("Temperatures:", temperatures)
    print("Pairs       :", list(pairwise(temperatures)))
    print("Changes     :", [later - earlier for earlier, later in pairwise(temperatures)])
    print("Too short for pairs:", list(pairwise([5])))


@question(19, "zip_longest() with unequal lengths")
def q19():
    names = ["Asha", "Ravi", "Meena"]
    marks = [90, 75]
    print("zip()         :", list(zip(names, marks)), "<- stops at the shortest")
    print("zip_longest() :", list(zip_longest(names, marks)))
    print("fillvalue=0   :", list(zip_longest(names, marks, fillvalue=0)))


@question(20, "Group consecutive equal values")
def q20():
    data = "AAAABBBCCDAA"
    groups = [(key, len(list(group))) for key, group in groupby(data)]
    print("Data  :", data)
    print("Groups:", groups, "<- the final A group is separate from the first")
    encoded = "".join(f"{key}{size}" for key, size in groups)
    print("Run-length encoding:", encoded)
    print("Decoded            :", "".join(key * size for key, size in groups))


@question(21, "Sort, then groupby() by category")
def q21():
    records = [("fruit", "apple"), ("veg", "carrot"), ("fruit", "mango"), ("dairy", "milk"),
               ("veg", "peas"), ("fruit", "banana"), ("dairy", "curd")]
    print("Without sorting:", [(key, len(list(g))) for key, g in groupby(records, key=operator.itemgetter(0))])
    ordered = sorted(records, key=operator.itemgetter(0))
    print("After sorting by category:")
    for category, items in groupby(ordered, key=operator.itemgetter(0)):
        print(f"  {category:<6}", [name for _, name in items])


@question(22, "All pairs with combinations()")
def q22():
    items = ["A", "B", "C", "D"]
    pairs = list(combinations(items, 2))
    print(pairs)
    print(f"{len(pairs)} pairs = C(4, 2) = {math.comb(4, 2)}; order does not matter, so (A, B) appears but (B, A) does not.")


@question(23, "Ordered pairs with permutations()")
def q23():
    items = ["A", "B", "C"]
    pairs = list(permutations(items, 2))
    print(pairs)
    print(f"{len(pairs)} ordered pairs = P(3, 2) = {math.perm(3, 2)}; here (A, B) and (B, A) are different.")


@question(24, "Combinations with repeated selections")
def q24():
    items = ["A", "B", "C"]
    repeated = list(combinations_with_replacement(items, 2))
    print("With replacement   :", repeated)
    print("Without replacement:", list(combinations(items, 2)))
    n, r = len(items), 2
    print(f"Count with replacement = C(n + r - 1, r) = C({n + r - 1}, {r}) = {math.comb(n + r - 1, r)} = {len(repeated)}")


@question(25, "Cartesian product of three option lists")
def q25():
    colors, sizes, styles = ["Red", "Blue"], ["S", "M", "L"], ["Plain", "Striped"]
    combos = list(product(colors, sizes, styles))
    for number, combo in enumerate(combos, start=1):
        print(f"{number:>2}. {' / '.join(combo)}")
    print(f"Total: {len(combos)}")


@question(26, "Count a product's results before generating it")
def q26():
    sizes = ask_numbers("Options in each of three lists (Enter = 3 4 5): ", [3, 4, 5])
    if len(sizes) < 1 or any(s < 0 for s in sizes):
        print("Please enter non-negative whole numbers.")
        return
    total = math.prod(sizes)
    print(f"\nExpected results = {' x '.join(map(str, sizes))} = {total:,}")
    if total <= 100_000:
        actual = sum(1 for _ in product(*(range(s) for s in sizes)))
        print(f"Generated and counted: {actual:,}  (matches: {actual == total})")
    else:
        print("That is too many to generate here, which is exactly why you calculate first.")
    print("\nA big example, never generated:")
    print(f"  10 lists of 10 options -> {10 ** 10:,} results")
    print(f"  20 lists of 10 options -> {math.prod([10] * 20):,} results")
    print("product() produces items lazily and has no len(); the multiplication tells you the size in advance.")


@question(27, "reduce(): product of a list")
def q27():
    numbers = [2, 3, 4, 5]
    print("reduce(mul):", reduce(operator.mul, numbers))
    print("lambda     :", reduce(lambda a, b: a * b, numbers))
    print("math.prod  :", math.prod(numbers), "(the built-in shortcut)")


@question(28, "reduce() with an initial value")
def q28():
    numbers = [1, 2, 3]
    print("With start 10      :", reduce(operator.add, numbers, 10))
    print("Empty list + start :", reduce(operator.add, [], 0))
    try:
        reduce(operator.add, [])
    except TypeError as err:
        print("Empty list, no start:", err)
    print("Building a string  :", repr(reduce(lambda text, n: text + str(n), numbers, "ids:")))


def power(base, exponent):
    return base ** exponent


@question(29, "partial(): fix an argument")
def q29():
    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)
    print("square(7) =", square(7), "| cube(3) =", cube(3))
    binary_to_int = partial(int, base=2)
    print("binary_to_int('1101') =", binary_to_int("1101"))
    greet = partial("{}, {}!".format, "Hello")
    print(greet("Asha"), "|", greet("Ravi"))
    print("Inspect:", square.func.__name__, square.args, square.keywords)


@lru_cache(maxsize=None)
def cached_fib(n):
    return n if n < 2 else cached_fib(n - 1) + cached_fib(n - 2)


@question(30, "lru_cache() for recursive Fibonacci")
def q30():
    cached_fib.cache_clear()
    print("fib(60)  =", cached_fib(60))
    print("fib(200) =", cached_fib(200))
    print("Cache    :", cached_fib.cache_info())
    cached_fib.cache_clear()


# ======================================================================
#  ADVANCED
# ======================================================================
@question(31, "Lazy pipeline with map, filter and itertools")
def q31():
    pulled = [0]

    def square(n):
        pulled[0] += 1
        return n * n

    source = count(1)                                         # endless
    squares = map(square, source)                             # nothing runs yet
    odd_squares = filter(lambda n: n % 2 == 1, squares)
    small = takewhile(lambda n: n < 200, odd_squares)
    print("Pipeline built. Values computed so far:", pulled[0])
    first_five = list(islice(small, 5))
    print("First five odd squares below 200:", first_five)
    print("Values the pipeline actually computed:", pulled[0], "(an endless source, yet only a few were touched)")
    rest = list(small)
    print("Remaining odd squares below 200:", rest, "| computed in total:", pulled[0])


def batched(iterable, size):
    """Yield lists of `size` items; the last batch may be shorter."""
    if size < 1:
        raise ValueError("size must be at least 1")
    iterator = iter(iterable)
    while batch := list(islice(iterator, size)):
        yield batch


@question(32, "Batches with islice()")
def q32():
    for batch in batched(range(1, 24), 5):
        print(batch)
    print("\nFirst 3 batches from an endless source:")
    for batch in islice(batched(count(100, 10), 4), 3):
        print(batch)
    try:
        list(batched([1], 0))
    except ValueError as err:
        print("\nsize 0 ->", err)
    if hasattr(itertools, "batched"):
        print("Python 3.12+ also has itertools.batched (it yields tuples instead of lists).")


@question(33, "Totals per category with groupby()")
def q33():
    transactions = [("Food", Decimal("120.50")), ("Travel", Decimal("300")), ("Food", Decimal("80.25")),
                    ("Rent", Decimal("9000")), ("Travel", Decimal("150.75")), ("Food", Decimal("45")),
                    ("Rent", Decimal("50"))]
    ordered = sorted(transactions, key=operator.itemgetter(0))
    print(f"{'Category':<10}{'Count':>6}{'Total':>12}")
    grand_total = Decimal(0)
    for category, group in groupby(ordered, key=operator.itemgetter(0)):
        amounts = [amount for _, amount in group]
        grand_total += sum(amounts)
        print(f"{category:<10}{len(amounts):>6}{sum(amounts):>12,.2f}")
    print(f"{'All':<10}{len(transactions):>6}{grand_total:>12,.2f}   (check: {sum(a for _, a in transactions):,.2f})")


@question(34, "Generate schedules, then filter invalid ones")
def q34():
    slots = ["9am", "11am", "2pm", "4pm"]
    tasks = ("Design", "Build", "Test")

    def is_valid(schedule):
        design, build, test = (slots.index(slot) for slot in schedule)
        return (len({design, build, test}) == 3          # no two tasks in the same slot
                and design < build                         # Design happens before Build
                and slots[test] != "4pm")                  # Test cannot be in the last slot

    every = list(product(slots, repeat=len(tasks)))
    valid = [s for s in every if is_valid(s)]
    print(f"All assignments: {len(every)} | valid after filtering: {len(valid)}")
    print("Rules: different slots, Design before Build, Test not at 4pm\n")
    for number, schedule in enumerate(valid, start=1):
        print(f"{number:>2}. " + ", ".join(f"{task} {slot}" for task, slot in zip(tasks, schedule)))
    distinct = len(list(permutations(slots, 3)))
    print(f"\nShortcut: permutations(slots, 3) already gives the {distinct} all-different assignments.")


@question(35, "Permutations vs combinations for different n and r")
def q35():
    ns = ask_numbers("Values of n (Enter = 4 6 10 20): ", [4, 6, 10, 20])
    rs = ask_numbers("Values of r (Enter = 2 3 5): ", [2, 3, 5])
    print(f"\n{'n':>4}{'r':>4}{'Permutations':>20}{'Combinations':>16}{'Ratio (= r!)':>14}")
    for n in ns:
        for r in rs:
            if n < 0 or r < 0 or r > n:
                continue
            perms, combos = math.perm(n, r), math.comb(n, r)
            note = ""
            if perms <= 5000:                              # verify small cases by really generating them
                ok = len(list(permutations(range(n), r))) == perms and len(list(combinations(range(n), r))) == combos
                note = "  verified" if ok else "  MISMATCH"
            print(f"{n:>4}{r:>4}{perms:>20,}{combos:>16,}{perms // combos:>14,}{note}")
    print("\nPermutations = combinations x r!, because each chosen group can be arranged in r! orders.")


def timed(func):
    """Decorator: print how long each call to `func` takes."""
    @wraps(func)                                    # keeps func's name and docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = (time.perf_counter() - start) * 1000
            print(f"    [{func.__name__}] took {elapsed:.2f} ms")
    return wrapper


@timed
def slow_sum(n):
    """Sum the first n squares."""
    return sum(i * i for i in range(n))


@question(36, "Timing decorator built with wraps()")
def q36():
    print("slow_sum(10) ->", slow_sum(10))
    print("slow_sum(500_000) ->", slow_sum(500_000))
    print("Metadata kept by wraps:", slow_sum.__name__, "|", slow_sum.__doc__)


def repeat_calls(times):
    """Decorator FACTORY: repeat_calls(3) returns the real decorator."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


def retry(attempts=3, exceptions=(Exception,)):
    """Try the function again after a failure, up to `attempts` times in total."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    print(f"    attempt {attempt}/{attempts} failed: {err}")
                    if attempt == attempts:
                        raise
        return wrapper
    return decorator


@question(37, "Decorators that take arguments")
def q37():
    @repeat_calls(3)
    def hello(name):
        print(f"    Hello, {name}!")

    print("@repeat_calls(3):")
    hello("Asha")

    state = {"calls": 0}

    @retry(attempts=3, exceptions=(ConnectionError,))
    def flaky():
        state["calls"] += 1
        if state["calls"] < 3:
            raise ConnectionError("server busy")
        return "data received"

    print("\n@retry(attempts=3) on a function that fails twice:")
    print("    result:", flaky())

    @retry(attempts=2, exceptions=(ConnectionError,))
    def always_fails():
        raise ConnectionError("offline")

    print("\n@retry(attempts=2) on a function that always fails:")
    try:
        always_fails()
    except ConnectionError as err:
        print("    gave up ->", err)
    print("\nThree layers: factory(config) -> decorator(func) -> wrapper(*args, **kwargs).")


@singledispatch
def process(value):
    return f"no special handling for {type(value).__name__}: {value!r}"


@process.register
def _(value: int):
    return f"integer {value}: square {value * value}, {'even' if value % 2 == 0 else 'odd'}"


@process.register
def _(value: str):
    vowels = sum(1 for ch in value.lower() if ch in "aeiou")
    return f"string {value!r}: {len(value)} characters, {vowels} vowels, reversed {value[::-1]!r}"


@process.register
def _(value: list):
    if value and all(isinstance(v, (int, float)) for v in value):
        return f"numeric list: sum {sum(value)}, average {sum(value) / len(value):.2f}, max {max(value)}"
    return f"list of {len(value)} items: {', '.join(map(str, value))}"


@process.register
def _(value: dict):
    numeric = [v for v in value.values() if isinstance(v, (int, float))]
    return f"dict with {len(value)} keys {sorted(map(str, value))}, numeric values sum to {sum(numeric)}"


@question(38, "singledispatch for int, str, list and dict")
def q38():
    for value in (7, "Hello World", [4, 8, 15], ["a", "b"], {"x": 1, "y": 2.5, "z": "n/a"}, 3.5, None):
        print(process(value))
    print("Registered types:", sorted(t.__name__ for t in process.registry if t is not object))


@total_ordering
class Version:
    """Software version such as '1.4.2'. Define __eq__ and __lt__; total_ordering fills in the rest."""

    def __init__(self, text):
        parts = [int(p) for p in text.split(".")]
        if not 1 <= len(parts) <= 3:
            raise ValueError("version needs 1 to 3 numeric parts")
        self.parts = tuple(parts + [0] * (3 - len(parts)))

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts == other.parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts < other.parts

    def __hash__(self):
        return hash(self.parts)

    def __repr__(self):
        return "Version('" + ".".join(map(str, self.parts)) + "')"


@question(39, "total_ordering for a custom class")
def q39():
    old, new = Version("1.4"), Version("1.10.2")
    print(f"{old!r} < {new!r}  :", old < new)
    print(f"{old!r} <= {new!r} :", old <= new, "<- generated by total_ordering")
    print(f"{old!r} > {new!r}  :", old > new, "<- generated")
    print(f"{old!r} >= {new!r} :", old >= new, "<- generated")
    print("'1.4' == '1.4.0'  :", Version("1.4") == Version("1.4.0"))
    versions = [Version(v) for v in ("2.0", "1.10", "1.2.5", "1.9", "1.10.1")]
    print("sorted:", sorted(versions))
    print("max   :", max(versions))
    print("Comparing with another type gives:", Version("1.0").__eq__(5), "(NotImplemented lets Python try the other side)")


class SalesReport:
    def __init__(self, sales):
        self.sales = list(sales)
        self.computations = 0

    @cached_property
    def summary(self):
        """Pretend this is expensive: it runs once per instance, then the result is stored."""
        self.computations += 1
        time.sleep(0.2)
        return {"count": len(self.sales), "total": sum(self.sales), "average": sum(self.sales) / len(self.sales)}


@question(40, "cached_property and invalidation")
def q40():
    report = SalesReport([100, 250, 175])
    for label in ("first access ", "second access"):
        start = time.perf_counter()
        result = report.summary
        print(f"{label}: {result}  ({(time.perf_counter() - start) * 1000:.1f} ms, computed {report.computations}x)")

    report.sales.append(1000)
    print("\nAfter adding a sale (cache NOT invalidated):", report.summary, "<- stale!")
    del report.summary                          # invalidation: remove the stored value
    print("After del report.summary             :", report.summary, f"(computed {report.computations}x)")
    print("The cached value lives in the instance's __dict__:", "summary" in report.__dict__)


@question(41, "cmp_to_key(): custom comparison sort")
def q41():
    words = ask_words("Words (Enter = banana Apple kiwi cherry fig date): ", ["banana", "Apple", "kiwi", "cherry", "fig", "date"])

    def compare(a, b):
        """Shorter first; equal lengths alphabetical ignoring case. Return -1, 0 or 1."""
        key_a, key_b = (len(a), a.lower()), (len(b), b.lower())
        return (key_a > key_b) - (key_a < key_b)

    print("Words:", words)
    print("Default sort    :", sorted(words))
    print("Length then A-Z :", sorted(words, key=cmp_to_key(compare)))

    def bigger_number_first(a, b):
        """Put a before b when 'ab' makes a larger number than 'ba'."""
        return -1 if a + b > b + a else (1 if a + b < b + a else 0)

    parts = ["3", "30", "34", "5", "9"]
    arranged = sorted(parts, key=cmp_to_key(bigger_number_first))
    print(f"\nClassic: arrange {parts} to form the biggest number")
    print("Result:", "".join(arranged), "<- impossible with a simple key, easy with a comparison")


def plain_fib(n, calls):
    calls[0] += 1
    return n if n < 2 else plain_fib(n - 1, calls) + plain_fib(n - 2, calls)


@question(42, "Ordinary recursion vs lru_cache")
def q42():
    n = 27
    calls = [0]
    start = time.perf_counter()
    plain_result = plain_fib(n, calls)
    plain_time = time.perf_counter() - start

    @lru_cache(maxsize=None)
    def memo_fib(k):
        return k if k < 2 else memo_fib(k - 1) + memo_fib(k - 2)

    start = time.perf_counter()
    cached_result = memo_fib(n)
    cached_time = time.perf_counter() - start
    print(f"fib({n}) plain : {plain_result} | {calls[0]:,} calls | {plain_time * 1000:.1f} ms")
    print(f"fib({n}) cached: {cached_result} | {memo_fib.cache_info().misses} calls | {cached_time * 1000:.3f} ms")
    print("Same answer:", plain_result == cached_result)
    print(f"The plain version repeats the same sub-problems; the cached one solves each of the {n + 1} values once.")


@question(43, "cache_info(): hits and misses")
def q43():
    @lru_cache(maxsize=3)
    def square(n):
        return n * n

    print(f"{'call':<12}{'result':<8}{'hit/miss':<10}cache_info")
    for n in (1, 2, 3, 1, 4, 2, 1):
        before = square.cache_info().hits
        value = square(n)
        outcome = "HIT" if square.cache_info().hits > before else "miss"
        print(f"square({n}){'':<4}{value:<8}{outcome:<10}{square.cache_info()}")
    info = square.cache_info()
    print(f"\nHit rate: {info.hits}/{info.hits + info.misses} = {info.hits / (info.hits + info.misses):.0%}")
    print("maxsize=3 keeps only the 3 most recently used results: calls 4 and 2 evicted the oldest entries.")


EXCHANGE = {"USD_INR": 80.0}


@lru_cache(maxsize=None)
def usd_to_inr(usd):
    return usd * EXCHANGE["USD_INR"]                 # depends on state OUTSIDE its arguments


@lru_cache(maxsize=None)
def usd_to_inr_safe(usd, rate):
    return usd * rate                                 # the changing value is part of the cache key


@question(44, "Stale results from caching external state")
def q44():
    usd_to_inr.cache_clear()
    print("Rate is 80 -> usd_to_inr(10) =", usd_to_inr(10))
    EXCHANGE["USD_INR"] = 85.0
    print("Rate becomes 85")
    print("usd_to_inr(10) =", usd_to_inr(10), "<- STALE (cached with the old rate)")
    print("usd_to_inr(20) =", usd_to_inr(20), "<- new key, uses the new rate: inconsistent answers!")
    usd_to_inr.cache_clear()
    print("\nFix 1: cache_clear() when the data changes ->", usd_to_inr(10))
    print("Fix 2: pass the changing value as an argument:")
    print("  usd_to_inr_safe(10, 80.0) =", usd_to_inr_safe(10, 80.0))
    print("  usd_to_inr_safe(10, 85.0) =", usd_to_inr_safe(10, 85.0))
    print("\nDo not cache functions that read time, files, databases, random numbers or global variables")
    print("unless you control when the cached values expire.")
    EXCHANGE["USD_INR"] = 80.0
    usd_to_inr.cache_clear()


# ----------------------------------------------------------------------
#  Q45: small utility toolkit (could be saved as its own module)
# ----------------------------------------------------------------------
def flatten(list_of_lists):
    """Lazily flatten one level of nesting."""
    return chain.from_iterable(list_of_lists)


def sliding_window(iterable, size):
    """Yield overlapping tuples of `size` consecutive items."""
    iterator = iter(iterable)
    window = deque(islice(iterator, size), maxlen=size)
    if len(window) == size:
        yield tuple(window)
    for item in iterator:
        window.append(item)
        yield tuple(window)


def unique_everseen(iterable):
    """Yield each item once, in first-seen order."""
    seen = set()
    for item in iterable:
        if item not in seen:
            seen.add(item)
            yield item


UTILITY_NAMES = ["timed", "retry", "batched", "flatten", "sliding_window", "unique_everseen"]


@question(45, "Utility toolkit: iterators + decorators together")
def q45():
    orders = [
        {"id": 1, "items": [("pen", 10), ("book", 120)]},
        {"id": 2, "items": [("bag", 700), ("pen", 10)]},
        {"id": 3, "items": [("book", 120), ("lamp", 340), ("pen", 10)]},
        {"id": 4, "items": [("mouse", 450)]},
    ]
    attempts = {"n": 0}

    @retry(attempts=3, exceptions=(IOError,))
    @timed
    def load_orders():
        """Simulated data source that fails once before succeeding."""
        attempts["n"] += 1
        if attempts["n"] == 1:
            raise IOError("temporary read error")
        return orders

    print("Toolkit:", ", ".join(UTILITY_NAMES))
    print("\n1) Load data with @retry and @timed")
    loaded = load_orders()

    print("\n2) Flatten all order lines lazily")
    lines = list(flatten(order["items"] for order in loaded))
    print("   ", lines)

    print("\n3) Unique products, in first-seen order")
    print("   ", list(unique_everseen(name for name, _ in lines)))

    print("\n4) Running revenue and 3-line moving average")
    prices = [price for _, price in lines]
    print("    running total :", list(accumulate(prices)))
    print("    moving average:", [round(sum(w) / len(w), 1) for w in sliding_window(prices, 3)])

    print("\n5) Process the lines in batches of 4")
    for batch in batched(lines, 4):
        print(f"    batch total {sum(price for _, price in batch):>5}: {[name for name, _ in batch]}")


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 62)
    print("        Python itertools & functools Practice")
    print("=" * 62)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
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
            print("Please enter a number from 1 to 45.")
            continue
        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Q{number}: {title} ---")
        try:
            func()
        except (KeyboardInterrupt, EOFError):
            print("\n(Demo cancelled.)")


if __name__ == "__main__":
    main()