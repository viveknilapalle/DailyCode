"""
iterators_generators_decorators.py
----------------------------------
Fifteen practice projects on iterators, generators, decorators and context managers.

   1. Custom iterator (Countdown)          9. Timing decorator
   2. Reusable iterable (NumberSequence)  10. Repeat decorator factory
   3. Fibonacci generator                 11. Validation decorator
   4. Prime number generator              12. Class-based context manager
   5. Generator expression practice       13. Generator-based context manager
   6. File line generator                 14. Multiple resources with ExitStack
   7. Generator pipeline                  15. Mini project: large log file analyzer
   8. Logging decorator

Each task runs a scripted demo with PASS/FAIL checks. Tasks 4, 12-15 also let you
experiment. Run the file, type a task number (1-15), 'm' for the menu, or 0 to quit.
Work files are created in a folder called "iterators_files" next to this script.
Needs Python 3.8 or newer.
"""

import contextlib
import inspect
import io
import math
import os
import random
import sys
import time
import tracemalloc
from contextlib import ExitStack, closing, contextmanager
from dataclasses import dataclass
from functools import wraps
from itertools import islice
from pathlib import Path
from reprlib import repr as short_repr

# ======================================================================
#  SHARED HELPERS
# ======================================================================
TASKS = {}  # {number: (title, function)}
FILES = Path(__file__).resolve().parent / "iterators_files"


def task(number, title):
    def register(func):
        TASKS[number] = (title, func)
        return func
    return register


def files_dir():
    FILES.mkdir(exist_ok=True)
    return FILES


def check(label, condition):
    print(f"  {'PASS' if condition else 'FAIL'}  {label}")
    return condition


def attempt(label, action):
    """Run action() and show either its result or the error it raised."""
    try:
        result = action()
        print(f"  OK     {label}" + (f" -> {result}" if result is not None else ""))
    except Exception as err:
        print(f"  ERROR  {label} -> {type(err).__name__}: {err}")


def require_int(value, what, low=None):
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{what} must be an integer (got {value!r})")
    if low is not None and value < low:
        raise ValueError(f"{what} must be at least {low} (got {value})")
    return value


# ======================================================================
#  TASK 1 - CUSTOM ITERATOR
# ======================================================================
class Countdown:
    """An ITERATOR: it is its own iterator, so it can be used only once."""

    def __init__(self, start):
        self.start = require_int(start, "start", low=0)
        self._current = self.start

    def __iter__(self):
        return self                                   # an iterator returns itself

    def __next__(self):
        if self._current < 0:
            raise StopIteration                       # the signal that the loop has finished
        value = self._current
        self._current -= 1
        return value


@task(1, "Custom iterator (Countdown)")
def task1():
    print("for loop:", end=" ")
    for number in Countdown(5):
        print(number, end=" ")
    print()
    counter = Countdown(2)
    print("manual next():", next(counter), next(counter), next(counter))
    attempt("next(counter) after the last value", lambda: next(counter))
    check("list(Countdown(3)) == [3, 2, 1, 0]", list(Countdown(3)) == [3, 2, 1, 0])
    check("Countdown(0) yields just 0", list(Countdown(0)) == [0])
    again = Countdown(3)
    list(again)
    check("a used-up Countdown yields nothing the second time", list(again) == [])
    one = Countdown(1)
    check("iter(c) is c (it is an iterator)", iter(one) is one)
    attempt("Countdown(-1)", lambda: Countdown(-1))
    attempt("Countdown('5')", lambda: Countdown("5"))
    print("\nWhat a for loop really does:")
    iterator = iter(Countdown(2))
    while True:
        try:
            print("  next ->", next(iterator))
        except StopIteration:
            print("  StopIteration -> the loop ends quietly")
            break


# ======================================================================
#  TASK 2 - REUSABLE ITERABLE
# ======================================================================
class _SequenceIterator:
    """A fresh iterator with its own position, created by NumberSequence.__iter__()."""

    def __init__(self, start, end, step):
        self._next_value, self._end, self._step = start, end, step

    def __iter__(self):
        return self

    def __next__(self):
        if (self._step > 0 and self._next_value > self._end) or (self._step < 0 and self._next_value < self._end):
            raise StopIteration
        value = self._next_value
        self._next_value += self._step
        return value


class NumberSequence:
    """An ITERABLE: every iter() call returns a new iterator, so it can be looped over again and again."""

    def __init__(self, start, end):
        self.start = require_int(start, "start")
        self.end = require_int(end, "end")
        self._step = 1 if self.start <= self.end else -1      # counts down when start > end; end is inclusive

    def __iter__(self):
        return _SequenceIterator(self.start, self.end, self._step)

    def __len__(self):
        return abs(self.end - self.start) + 1

    def __repr__(self):
        return f"NumberSequence({self.start}, {self.end})"


@task(2, "Reusable iterable (NumberSequence)")
def task2():
    numbers = NumberSequence(1, 5)
    first, second = list(numbers), list(numbers)
    print("first pass :", first)
    print("second pass:", second)
    check("the same object can be iterated repeatedly", first == second == [1, 2, 3, 4, 5])
    check("len() works", len(numbers) == 5)
    check("iter() returns a different iterator each time", iter(numbers) is not iter(numbers))
    check("it is NOT an iterator itself (no __next__)", not hasattr(numbers, "__next__"))
    pairs = [(a, b) for a in NumberSequence(1, 3) for b in NumberSequence(1, 2)]
    print("nested loops over the same kind of object:", pairs)
    check("nested loops give all 6 pairs", len(pairs) == 6)
    inner = Countdown(1)
    check("a plain iterator breaks nested loops: 3 x 2 should give 6 pairs, gives 2 (inner is used up)",
          len([(a, b) for a in range(3) for b in inner]) == 2)
    check("start > end counts down", list(NumberSequence(3, 1)) == [3, 2, 1])
    check("start == end gives one value", list(NumberSequence(7, 7)) == [7])
    check("sum() and max() work on it", (sum(numbers), max(numbers)) == (15, 5))
    attempt("NumberSequence(1, 'x')", lambda: NumberSequence(1, "x"))


# ======================================================================
#  TASK 3 - FIBONACCI GENERATOR
# ======================================================================
def fibonacci(count):
    """Yield exactly `count` Fibonacci numbers: 0, 1, 1, 2, 3, 5, ..."""
    require_int(count, "count", low=0)            # checked immediately, not on the first next()
    return _fibonacci(count)


def _fibonacci(count):
    a, b = 0, 1
    for _ in range(count):
        yield a
        a, b = b, a + b


@task(3, "Fibonacci generator")
def task3():
    gen = fibonacci(6)
    print("next() calls:", next(gen), next(gen), next(gen), next(gen), next(gen), next(gen))
    attempt("next() once the 6 values are used up", lambda: next(gen))
    print("for loop    :", list(fibonacci(10)))
    check("exactly the requested number of values", all(len(list(fibonacci(n))) == n for n in range(0, 15)))
    check("count 0 gives nothing", list(fibonacci(0)) == [])
    check("first values are right", list(fibonacci(8)) == [0, 1, 1, 2, 3, 5, 8, 13])
    check("it is a lazy generator", inspect.isgenerator(fibonacci(5)))
    big = list(fibonacci(100))[-1]
    check("handles big numbers (the 100th value has 21 digits)", len(str(big)) == 21)
    attempt("fibonacci(-1) fails immediately", lambda: fibonacci(-1))
    attempt("fibonacci('3') fails immediately", lambda: fibonacci("3"))


# ======================================================================
#  TASK 4 - PRIME NUMBER GENERATOR
# ======================================================================
def is_prime(number):
    if number < 2:
        return False
    if number % 2 == 0:
        return number == 2
    for divisor in range(3, math.isqrt(number) + 1, 2):       # only odd divisors up to the square root
        if number % divisor == 0:
            return False
    return True


def primes_in_range(start, end=None):
    """Yield primes from start to end (both included). With end=None the generator never stops."""
    require_int(start, "start")
    if end is not None:
        require_int(end, "end")
        if end < start:
            raise ValueError(f"end ({end}) must not be smaller than start ({start})")
    return _primes(max(start, 2), end)


def _primes(start, end):
    number = start
    while end is None or number <= end:
        if is_prime(number):
            yield number                                      # nothing is stored: one prime at a time
        number += 1


@task(4, "Prime number generator")
def task4():
    print("Primes 1-50   :", list(primes_in_range(1, 50)))
    print("Primes 100-130:", list(primes_in_range(100, 130)))
    check("number of primes below 10,000 is 1229 (counted without a list)", sum(1 for _ in primes_in_range(2, 10_000)) == 1229)
    check("2 is included, 1 and 0 are not", list(primes_in_range(0, 3)) == [2, 3])
    check("an empty range gives nothing", list(primes_in_range(24, 28)) == [])
    check("one-number range", list(primes_in_range(13, 13)) == [13])
    check("first 5 primes after one million (infinite generator + islice)",
          list(islice(primes_in_range(1_000_000), 5)) == [1000003, 1000033, 1000037, 1000039, 1000081])
    check("it is a generator, not a list", inspect.isgenerator(primes_in_range(1, 10)))
    attempt("primes_in_range(10, 5)", lambda: primes_in_range(10, 5))
    attempt("primes_in_range('a', 5)", lambda: primes_in_range("a", 5))
    print("\nTry a range (for example '90 120'; blank to stop). Results are printed as they are produced:")
    while True:
        text = input("range> ").split()
        if not text:
            break
        try:
            low, high = int(text[0]), int(text[1])
            for prime in primes_in_range(low, high):
                print(prime, end=" ")
            print()
        except (ValueError, IndexError, TypeError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 5 - GENERATOR EXPRESSION PRACTICE
# ======================================================================
def peak_memory(action):
    """Peak extra memory (bytes) used while running action(), measured with tracemalloc."""
    tracemalloc.start()
    try:
        action()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


@task(5, "Generator expression practice")
def task5():
    numbers = [1, 2, 3, 4, 5, 6, 9, 10, 15, 20, 25, 30, 45, 60, 75, 90]
    squares = (n * n for n in numbers)
    evens = (n for n in numbers if n % 2 == 0)
    by_3_and_5 = (n for n in numbers if n % 3 == 0 and n % 5 == 0)
    print("numbers          :", numbers)
    print("squares          :", list(squares))
    print("even numbers     :", list(evens))
    print("divisible by 3&5 :", list(by_3_and_5))
    total = sum(n * n for n in numbers)                      # no extra brackets needed inside sum()
    print("sum of squares   :", total)
    check("sum of squares is correct", total == sum([n * n for n in numbers]) == 21772)
    check("multiples of 15 are found", list(n for n in numbers if n % 15 == 0) == [15, 30, 45, 60, 75, 90])

    print("\nA generator expression can be used only once:")
    gen = (n for n in numbers)
    check("first pass has values", len(list(gen)) == 16)
    check("second pass is empty (it is exhausted)", list(gen) == [])
    as_list = [n for n in numbers]
    check("a list can be reused", len(as_list) == len(as_list) == 16)

    print("\nEvaluation is lazy (nothing runs until a value is requested):")
    calls = []
    lazy = (calls.append(n) or n * n for n in range(5))
    check("no work done after creating the generator", calls == [])
    next(lazy)
    check("one value requested -> one item processed", calls == [0])

    print("\nMemory comparison for one million squares:")
    size = 1_000_000
    list_comp = [n * n for n in range(size)]
    gen_exp = (n * n for n in range(size))
    print(f"  sys.getsizeof(list comprehension)    : {sys.getsizeof(list_comp):>10,} bytes (just the list's pointers)")
    print(f"  sys.getsizeof(generator expression)  : {sys.getsizeof(gen_exp):>10,} bytes")
    del list_comp, gen_exp
    n = 300_000
    peak_list = peak_memory(lambda: sum([x * x for x in range(n)]))
    peak_gen = peak_memory(lambda: sum(x * x for x in range(n)))
    print(f"  peak memory while summing {n:,} squares:")
    print(f"     with a list    : {peak_list:>12,} bytes")
    print(f"     with a generator: {peak_gen:>12,} bytes")
    check("the generator needs far less memory", peak_gen * 100 < peak_list)
    print("  The list holds every value at once; the generator holds only the current one.")
    print("  Use a list when you need to reuse, index or sort the values; use a generator to stream them once.")


# ======================================================================
#  TASK 6 - FILE LINE GENERATOR
# ======================================================================
def read_lines(path, *, skip_empty=False, strip_newline=True, verbose=False):
    """Yield the lines of a UTF-8 text file one at a time. Whitespace-only lines count as empty."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"No such file: {path}")          # raised at once, before any iteration
    return _line_generator(path, skip_empty, strip_newline, verbose)


def _line_generator(path, skip_empty, strip_newline, verbose):
    try:
        with open(path, encoding="utf-8") as handle:             # the with-block guarantees the file is closed
            if verbose:
                print("    [file opened]")
            for line in handle:
                if skip_empty and not line.strip():
                    continue
                yield line.rstrip("\r\n") if strip_newline else line
    finally:
        if verbose:
            print("    [file closed]")                           # runs after 'with' has closed the handle


SAMPLE_LINES = "First line\n\nSecond line with unicode: café ☕\n   \nFourth line\n日本語の行\n"


@task(6, "File line generator")
def task6():
    path = files_dir() / "sample_lines.txt"
    path.write_text(SAMPLE_LINES, encoding="utf-8")
    all_lines = list(read_lines(path))
    non_empty = list(read_lines(path, skip_empty=True))
    print("all lines      :", all_lines)
    print("non-empty lines:", non_empty)
    check("6 lines in total", len(all_lines) == 6)
    check("skip_empty removes blank and whitespace-only lines", non_empty == ["First line", "Second line with unicode: café ☕", "Fourth line", "日本語の行"])
    check("UTF-8 text is read correctly", "café ☕" in all_lines[2] and all_lines[5] == "日本語の行")
    check("strip_newline=False keeps newlines", list(read_lines(path, strip_newline=False))[0] == "First line\n")

    print("\nFile handling:")
    print("  Fully consumed:")
    list(read_lines(path, verbose=True))
    print("  Stopped early, then closed explicitly:")
    gen = read_lines(path, verbose=True)
    next(gen)
    handle = gen.gi_frame.f_locals["handle"]                   # peeking inside, for demonstration only
    print("    handle.closed while the generator is paused:", handle.closed)
    gen.close()
    check("closing the generator closes the file", handle.closed)
    print("  Using contextlib.closing() so an early break or an error still closes the file:")
    with closing(read_lines(path, verbose=True)) as lines:
        for line in lines:
            print("    got:", line)
            break
    attempt("read_lines('missing.txt')", lambda: read_lines(files_dir() / "missing.txt"))
    bad = files_dir() / "not_utf8.bin"
    bad.write_bytes(b"ok line\n\xff\xfe broken\n")
    attempt("a file that is not valid UTF-8", lambda: list(read_lines(bad)))


# ======================================================================
#  TASK 7 - GENERATOR PIPELINE
# ======================================================================
def integers(start, stop):
    yield from range(start, stop)


def only_even(values):
    for value in values:
        if value % 2 == 0:
            yield value


def squared(values):
    for value in values:
        yield value * value


def greater_than(values, threshold):
    for value in values:
        if value > threshold:
            yield value


def traced(label, values):
    """Pass values through unchanged while printing them, to show how the stages interleave."""
    for value in values:
        print(f"      {label:<8} produced {value}")
        yield value


@task(7, "Generator pipeline")
def task7():
    pipeline = greater_than(squared(only_even(integers(1, 21))), 50)
    print("pipeline object:", pipeline)
    result = list(pipeline)
    print("result          :", result)
    check("matches the same logic written with a list", result == [n * n for n in range(1, 21) if n % 2 == 0 and n * n > 50])
    check("every stage is a generator (no intermediate lists)", all(inspect.isgenerator(g) for g in (
        integers(1, 3), only_even(integers(1, 3)), squared(integers(1, 3)), greater_than(integers(1, 3), 1))))
    check("the first stage can be a huge range: first 3 results from 10**12 numbers",
          list(islice(greater_than(squared(only_even(integers(1, 10**12))), 50), 3)) == [64, 100, 144])

    print("\nHow the values flow, one at a time (range 1-6, threshold 5):")
    flow = greater_than(traced("squared", squared(traced("even", only_even(traced("integer", integers(1, 7)))))), 5)
    for value in flow:
        print(f"   -> final value {value}")
    print("\nEach number travels through all stages before the next number starts.")


# ======================================================================
#  TASK 8 - LOGGING DECORATOR
# ======================================================================
def log_calls(func):
    """Print the function name, arguments and result (or the exception) of every call."""
    @wraps(func)                                   # keeps __name__, __doc__ and other metadata of func
    def wrapper(*args, **kwargs):
        print(f"[log] calling {func.__name__}")
        print(f"[log]   positional arguments: {short_repr(args)}")
        print(f"[log]   keyword arguments   : {short_repr(kwargs)}")
        try:
            result = func(*args, **kwargs)
        except Exception as err:
            print(f"[log]   raised {type(err).__name__}: {err}")
            raise
        print(f"[log]   return value        : {short_repr(result)}")
        return result                              # the original result is passed on unchanged
    return wrapper


@log_calls
def add(a, b=0):
    """Return a + b."""
    return a + b


@log_calls
def greet(name, *, punctuation="!"):
    """Return a greeting."""
    return f"Hello, {name}{punctuation}"


@log_calls
def divide(a, b):
    """Return a / b."""
    return a / b


@task(8, "Logging decorator")
def task8():
    check("add(2, 3) returns 5", add(2, 3) == 5)
    check("keyword arguments work", add(a=10, b=5) == 15)
    check("keyword-only parameter", greet("Asha", punctuation="?") == "Hello, Asha?")
    attempt("divide(1, 0) (logged, then re-raised)", lambda: divide(1, 0))
    check("function name is preserved", add.__name__ == "add")
    check("docstring is preserved", add.__doc__ == "Return a + b.")
    check("the original function is available as __wrapped__", add.__wrapped__(1, 1) == 2)
    check("signature is preserved", str(inspect.signature(greet)) == "(name, *, punctuation='!')")

    def without_wraps(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper

    @without_wraps
    def sample():
        """Original docstring."""
    check("without @wraps the name would be lost", sample.__name__ == "wrapper" and sample.__doc__ is None)


# ======================================================================
#  TASK 9 - TIMING DECORATOR
# ======================================================================
def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        outcome = "returned"
        try:
            return func(*args, **kwargs)
        except BaseException as err:
            outcome = f"raised {type(err).__name__}"
            raise                                   # never hide the exception
        finally:
            elapsed = time.perf_counter() - start   # runs on success AND on failure
            print(f"[timed] {func.__name__} {outcome} after {elapsed * 1000:.3f} ms")
    return wrapper


@timed
def sum_of_squares(n):
    return sum(i * i for i in range(n))


@timed
def always_fails():
    time.sleep(0.01)
    raise ValueError("something went wrong")


@task(9, "Timing decorator")
def task9():
    check("calculation result is unchanged", sum_of_squares(100_000) == 333328333350000)
    attempt("always_fails()", always_fails)
    with contextlib.redirect_stdout(io.StringIO()) as buffer:
        sum_of_squares(10)
        try:
            always_fails()
        except ValueError:
            pass
    lines = buffer.getvalue().splitlines()
    check("timing line printed after success", "sum_of_squares returned" in lines[0])
    check("timing line printed after an exception", "always_fails raised ValueError" in lines[1])
    check("the failing call took at least 10 ms", float(lines[1].split("after")[1].split("ms")[0]) >= 9)
    check("name preserved", sum_of_squares.__name__ == "sum_of_squares")
    print("\nperf_counter() is a high-resolution clock for measuring durations; it is not wall-clock time.")


# ======================================================================
#  TASK 10 - REPEAT DECORATOR
# ======================================================================
def repeat(times):
    """Decorator factory: run the decorated function `times` times.

    Decision: the wrapper returns a LIST with the result of every call (in order). That keeps all
    the information; returning only the last result would silently discard the others.
    """
    if callable(times):
        raise TypeError("Use @repeat(3) with parentheses and a count")
    require_int(times, "times", low=1)

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


@repeat(3)
def say_hello(name):
    print(f"   Hello, {name}!")


calls_made = []


@repeat(4)
def next_number():
    calls_made.append(len(calls_made) + 1)
    return calls_made[-1]


@task(10, "Repeat decorator factory")
def task10():
    print("A function that prints:")
    result = say_hello("Asha")
    check("it printed three times and returned a list of three Nones", result == [None, None, None])
    values = next_number()
    print("A function that returns a value:", values)
    check("every result is returned in order", values == [1, 2, 3, 4])
    check("the function really ran 4 times", len(calls_made) == 4)
    check("name preserved", next_number.__name__ == "next_number")

    @repeat(1)
    def once():
        return "x"
    check("repeat(1) returns a one-item list", once() == ["x"])
    attempt("@repeat(0)", lambda: repeat(0))
    attempt("@repeat(2.5)", lambda: repeat(2.5))
    attempt("@repeat without parentheses", lambda: repeat(say_hello))
    print("\nThree layers: repeat(3) -> decorator(func) -> wrapper(*args, **kwargs).")
    print("The outer function receives the decorator's setting, the middle one receives the function.")


# ======================================================================
#  TASK 11 - VALIDATION DECORATOR
# ======================================================================
def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


# Step 1: the simple version - one positive number.
def require_positive(func):
    @wraps(func)
    def wrapper(value):
        if not _is_number(value) or value <= 0:
            raise ValueError(f"{func.__name__}() needs a positive number (got {value!r})")
        return func(value)
    return wrapper


# Step 2: validators plus a decorator factory that supports positional, keyword and default arguments.
def positive(value):
    if not _is_number(value) or value <= 0:
        raise ValueError(f"must be a positive number (got {value!r})")


def positive_int(value):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"must be a positive whole number (got {value!r})")


def non_empty_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"must be non-empty text (got {value!r})")


def between(low, high):
    def check_range(value):
        if not _is_number(value) or not low <= value <= high:
            raise ValueError(f"must be a number from {low} to {high} (got {value!r})")
    return check_range


def validate_args(**rules):
    """@validate_args(price=positive, quantity=positive_int): check named parameters before the call."""
    def decorator(func):
        signature = inspect.signature(func)
        unknown = set(rules) - set(signature.parameters)
        if unknown:
            raise TypeError(f"{func.__name__}() has no parameter(s) named {', '.join(sorted(unknown))}")

        @wraps(func)
        def wrapper(*args, **kwargs):
            bound = signature.bind(*args, **kwargs)        # maps positional AND keyword arguments to names
            bound.apply_defaults()                         # so default values are validated too
            for name, rule in rules.items():
                try:
                    rule(bound.arguments[name])
                except ValueError as err:
                    raise ValueError(f"{func.__name__}(): argument '{name}' {err}") from None
            return func(*args, **kwargs)
        return wrapper
    return decorator


@require_positive
def circle_area(radius):
    return math.pi * radius ** 2


@validate_args(price=positive, quantity=positive_int, discount=between(0, 100))
def total_cost(price, quantity=1, *, discount=0):
    return round(price * quantity * (1 - discount / 100), 2)


@validate_args(name=non_empty_text)
def shout(name):
    return name.upper() + "!"


@task(11, "Validation decorator")
def task11():
    print("Step 1 - one positive number:")
    check("circle_area(2) works", round(circle_area(2), 2) == 12.57)
    attempt("circle_area(-1)", lambda: circle_area(-1))
    attempt("circle_area('2')", lambda: circle_area("2"))
    attempt("circle_area(True)", lambda: circle_area(True))
    attempt("circle_area(float('nan'))", lambda: circle_area(float("nan")))
    print("\nStep 2 - named rules, keyword arguments and defaults:")
    check("positional call", total_cost(10, 3) == 30)
    check("keyword call", total_cost(price=10, quantity=3, discount=10) == 27)
    check("default quantity is accepted", total_cost(5) == 5)
    attempt("total_cost(-5)", lambda: total_cost(-5))
    attempt("total_cost(price=10, quantity=0)", lambda: total_cost(price=10, quantity=0))
    attempt("total_cost(10, 2.5)", lambda: total_cost(10, 2.5))
    attempt("total_cost(10, discount=150)", lambda: total_cost(10, discount=150))
    attempt("shout('  ')", lambda: shout("  "))
    check("shout('asha') works", shout("asha") == "ASHA!")
    attempt("total_cost() (missing argument)", lambda: total_cost())
    attempt("rule for a parameter that does not exist", lambda: validate_args(prise=positive)(lambda price: price))
    check("metadata preserved", total_cost.__name__ == "total_cost")
    print("\nDesign: inspect.signature(...).bind() lets one wrapper handle positional, keyword and default values.")


# ======================================================================
#  TASK 12 - CLASS-BASED CONTEXT MANAGER
# ======================================================================
class Session:
    """A context manager that hands out itself: a small workspace that records notes."""

    def __init__(self, name):
        self.name = name
        self.notes = []
        self.closed = False

    def __enter__(self):
        print(f"  [setup] opening session '{self.name}'")
        return self                                # the value bound by 'as'

    def add_note(self, text):
        if self.closed:
            raise RuntimeError("session is closed")
        self.notes.append(text)

    def __exit__(self, exc_type, exc_value, traceback):
        self.closed = True
        status = "normally" if exc_type is None else f"because of {exc_type.__name__}: {exc_value}"
        print(f"  [cleanup] closing session '{self.name}' after {len(self.notes)} note(s), left {status}")
        return False                                # False (or None) = do NOT suppress the exception


@task(12, "Class-based context manager")
def task12():
    print("Normal execution:")
    with Session("demo") as session:
        session.add_note("first")
        session.add_note("second")
        print("  inside the block, session is", session.name)
    check("cleanup ran and the session is closed", session.closed and session.notes == ["first", "second"])

    print("\nException inside the block:")
    try:
        with Session("failing") as failing:
            failing.add_note("before the error")
            raise ValueError("boom")
    except ValueError as err:
        print("  caught outside the with-block:", err)
        check("the exception was NOT suppressed", str(err) == "boom")
    check("cleanup still ran", failing.closed)
    attempt("using the session after the block", lambda: failing.add_note("late"))
    print("\n__exit__(exc_type, exc_value, traceback) receives the exception details; returning True would hide the error.")


# ======================================================================
#  TASK 13 - GENERATOR-BASED CONTEXT MANAGER
# ======================================================================
_MISSING = object()


@contextmanager
def temporary_value(mapping, key, value):
    """Temporarily set mapping[key] = value; restore the previous state afterwards, even after an error."""
    previous = mapping.get(key, _MISSING)
    mapping[key] = value
    try:
        yield mapping                               # the with-block runs here
    finally:                                        # always executed, including when the block raised
        if previous is _MISSING:
            mapping.pop(key, None)                  # the key did not exist before: remove it again
        else:
            mapping[key] = previous


@task(13, "Generator-based context manager")
def task13():
    config = {"mode": "normal", "debug": False}
    with temporary_value(config, "debug", True) as active:
        print("  inside:", active)
        check("value changed inside the block", config["debug"] is True)
    check("value restored afterwards", config == {"mode": "normal", "debug": False})

    try:
        with temporary_value(config, "mode", "test"):
            check("changed before the error", config["mode"] == "test")
            raise RuntimeError("failure inside the block")
    except RuntimeError as err:
        check("the exception propagated", str(err) == "failure inside the block")
    check("value restored even after the exception", config["mode"] == "normal")

    with temporary_value(config, "new_key", 42):
        check("a new key exists inside", config["new_key"] == 42)
    check("a key that did not exist is removed again", "new_key" not in config)

    with temporary_value(config, "debug", "outer"):
        with temporary_value(config, "debug", "inner"):
            check("nested: inner value", config["debug"] == "inner")
        check("nested: back to the outer value", config["debug"] == "outer")
    check("nested: back to the original", config["debug"] is False)
    print("\nCode before 'yield' is setup, code after it (in try/finally) is cleanup.")


# ======================================================================
#  TASK 14 - MULTIPLE RESOURCE MANAGER (ExitStack)
# ======================================================================
def write_to_all(names, folder):
    """Open one file per name (the number is only known at runtime), write a line to each, close them all."""
    handles = []
    with ExitStack() as stack:
        for name in names:
            handle = stack.enter_context(open(folder / name, "w", encoding="utf-8"))
            handles.append(handle)
        for number, handle in enumerate(handles, start=1):
            handle.write(f"line written to file {number}\n")
        print(f"  inside the block: {sum(not h.closed for h in handles)} of {len(handles)} files open")
    return handles


@task(14, "Multiple resources (ExitStack)")
def task14():
    folder = files_dir() / "exitstack_demo"
    folder.mkdir(exist_ok=True)
    default = "a.txt b.txt c.txt d.txt"
    text = input(f"File names, separated by spaces (Enter = {default}): ").split() or default.split()
    names = [name for name in text if Path(name).name == name and name not in (".", "..")]
    if len(names) != len(text):
        print("  (names containing folders were ignored)")
    names = list(dict.fromkeys(names))                  # drop duplicates, keep the order
    handles = write_to_all(names, folder)
    check(f"all {len(handles)} files are closed after the block", all(h.closed for h in handles))
    for name in names:
        content = (folder / name).read_text(encoding="utf-8")
        check(f"{name} contains its line", content.startswith("line written to file"))

    print("\nIf opening one file fails, the files opened before it are still closed:")
    opened = []
    try:
        with ExitStack() as stack:
            for name in ("ok1.txt", "ok2.txt", "missing_folder/bad.txt"):
                opened.append(stack.enter_context(open(folder / name, "w", encoding="utf-8")))
    except FileNotFoundError as err:
        print("  caught:", type(err).__name__)
    check("the 2 files opened before the failure were closed", len(opened) == 2 and all(h.closed for h in opened))
    print("\nExitStack suits a number of resources that is not known when you write the code.")


# ======================================================================
#  TASK 15 - MINI PROJECT: LARGE LOG FILE ANALYZER
# ======================================================================
@dataclass
class AnalysisResult:
    keyword: str
    total_lines: int
    matching_lines: int
    shown: list


def log_analysis(func):
    """Decorator: report when an analysis starts and ends, and how long it took."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[analysis] started : {func.__name__}")
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"[analysis] finished: {func.__name__} in {time.perf_counter() - start:.3f} s")
    return wrapper


@contextmanager
def open_log(path):
    """Manage the log file: open as UTF-8 (undecodable bytes replaced), always close."""
    handle = open(path, "r", encoding="utf-8", errors="replace")
    try:
        yield handle
    finally:
        handle.close()


def lines_of(handle):
    for line in handle:                              # the file object itself reads lazily, line by line
        yield line.rstrip("\r\n")


def containing(lines, keyword, ignore_case=True):
    needle = keyword.lower() if ignore_case else keyword
    for line in lines:
        if needle in (line.lower() if ignore_case else line):
            yield line


@log_analysis
def analyze_log(path, keyword, *, show=False, limit=10, ignore_case=True):
    """Count lines containing `keyword` in one streaming pass; keep at most `limit` matches in memory."""
    if not keyword:
        raise ValueError("keyword cannot be empty")
    total = matches = 0
    shown = []
    with open_log(path) as handle:
        counted = lines_of(handle)

        def count_all(lines):                        # a tiny pass-through stage that counts every line
            nonlocal total
            for line in lines:
                total += 1
                yield line

        for line in containing(count_all(counted), keyword, ignore_case):
            matches += 1
            if show and len(shown) < limit:
                shown.append(line)
    return AnalysisResult(keyword, total, matches, shown)


def make_sample_log(path, lines=100_000):
    """Create a large sample log once (deterministic content)."""
    rng = random.Random(42)
    levels = ["INFO"] * 8 + ["WARNING"] * 3 + ["ERROR"] * 2 + ["DEBUG"] * 5
    messages = ["request handled", "cache miss", "database timeout", "user login", "payment processed", "disk almost full"]
    with open(path, "w", encoding="utf-8") as out:
        for i in range(lines):
            out.write(f"2026-12-23 {i // 3600 % 24:02d}:{i // 60 % 60:02d}:{i % 60:02d} {rng.choice(levels)} {rng.choice(messages)} id={i}\n")


@task(15, "Mini project: large log file analyzer")
def task15():
    path = files_dir() / "big_app.log"
    if not path.exists() or path.stat().st_size < 1_000_000:
        print("Creating a sample log with 100,000 lines (once)...")
        make_sample_log(path)
    print(f"Log file: {path} ({path.stat().st_size / 1_000_000:.1f} MB)\n")

    result = analyze_log(path, "ERROR", show=True, limit=3)
    print(f"Lines read: {result.total_lines:,} | lines containing 'ERROR': {result.matching_lines:,}")
    for line in result.shown:
        print("   ", line)
    brute_force = sum(1 for line in open(path, encoding="utf-8") if "error" in line.lower())
    check("count agrees with a simple check", result.matching_lines == brute_force and result.total_lines == 100_000)

    result = analyze_log(path, "timeout")
    check("another keyword works, case-insensitive", result.matching_lines > 0 and result.shown == [])
    result = analyze_log(path, "no-such-text")
    check("no matches gives zero", result.matching_lines == 0)
    attempt("empty keyword", lambda: analyze_log(path, ""))
    attempt("missing file", lambda: analyze_log(files_dir() / "nope.log", "x"))

    print("\nMemory check (peak extra memory while streaming 100,000 lines):")
    peak = peak_memory(lambda: analyze_log(path, "ERROR", show=True, limit=10))
    print(f"  peak: {peak / 1024:.1f} KB although the file is {path.stat().st_size / 1_000_000:.1f} MB")
    check("memory use is a small fraction of the file size", peak < path.stat().st_size / 20)

    print("\nYour turn (blank keyword to stop):")
    while True:
        keyword = input("keyword> ").strip()
        if not keyword:
            break
        show = input("  show matching lines? (y/N): ").strip().lower() == "y"
        outcome = analyze_log(path, keyword, show=show, limit=5)
        print(f"  {outcome.matching_lines:,} of {outcome.total_lines:,} lines contain '{keyword}'")
        for line in outcome.shown:
            print("   ", line)
        if show and outcome.matching_lines > len(outcome.shown):
            print(f"    ... and {outcome.matching_lines - len(outcome.shown):,} more")


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 58)
    print("   Iterators, Generators, Decorators, Context Managers")
    print("=" * 58)
    for number, (title, _) in TASKS.items():
        print(f"  {number:>2}. {title}")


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
        if not choice.isdigit() or int(choice) not in TASKS:
            print("Please enter a number from 1 to 15.")
            continue
        number = int(choice)
        print(f"\n--- Task {number}: {TASKS[number][0]} ---")
        try:
            TASKS[number][1]()
        except (KeyboardInterrupt, EOFError):
            print("\n(Task cancelled.)")


if __name__ == "__main__":
    main()