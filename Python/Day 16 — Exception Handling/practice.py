"""
exceptions_practice.py
----------------------
44 practice demos on Python exception handling.

  A - Understanding exceptions        (Q1-8)
  B - try and except                  (Q9-16)
  C - else and finally                (Q17-22)
  D - Raising exceptions              (Q23-29)
  E - Custom exceptions & propagation (Q30-36)
  F - Practical application           (Q37-44)

Most demos use sample data and print their results. Q9, Q10, Q11, Q37, Q38 and
Q40 ask for keyboard input. Run the file, type a question number (1-44),
'm' for the menu, or 0 to quit. Needs Python 3.8 or newer.
"""

import logging
import math
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import traceback
import unittest
from contextlib import contextmanager
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - Understanding Exceptions", 1, 8),
    ("B - try and except", 9, 16),
    ("C - else and finally", 17, 22),
    ("D - Raising Exceptions", 23, 29),
    ("E - Custom Exceptions & Propagation", 30, 36),
    ("F - Practical Application", 37, 44),
]


def question(number, title):
    """Register a function as demo `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  SHARED HELPERS
# ======================================================================
def show_traceback():
    """Print the traceback of the exception being handled right now."""
    print("Python's traceback would look like this:")
    print(textwrap.indent(traceback.format_exc().rstrip(), "    "))


@contextmanager
def temp_folder():
    """A temporary folder that is deleted afterwards."""
    base = Path(tempfile.mkdtemp(prefix="exc_demo_"))
    try:
        yield base
    finally:
        shutil.rmtree(base, ignore_errors=True)


# ======================================================================
#  REUSABLE EXCEPTIONS AND FUNCTIONS (used by several demos and tests)
# ======================================================================
class InvalidAgeError(ValueError):
    """Raised when an age is missing, not a whole number or out of range."""


class InsufficientBalanceError(Exception):
    """Raised when a withdrawal is larger than the available balance."""


class DetailedBalanceError(InsufficientBalanceError):
    """Insufficient balance, carrying the numbers that explain why."""

    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        self.shortfall = amount - balance
        super().__init__(f"Cannot withdraw {amount}: balance is {balance} "
                         f"(short by {self.shortfall})")


class EmptyDataError(ValueError):
    """Raised when a report is requested without any data."""


def safe_divide(a, b):
    """Return a / b. Raises ZeroDivisionError with a clear message if b is 0."""
    if b == 0:
        raise ZeroDivisionError("Denominator must not be zero")
    return a / b


def withdraw(balance, amount):
    """Return the new balance after a withdrawal.

    Raises:
        ValueError: if amount is not a positive number.
        DetailedBalanceError: if amount is more than the balance.
    """
    if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
        raise ValueError("Withdrawal amount must be a positive number")
    if amount > balance:
        raise DetailedBalanceError(balance, amount)
    return balance - amount


def report_summary(title, *values):
    """Summarise numeric values.

    Raises:
        ValueError: if the title is blank or a value is NaN/infinite.
        EmptyDataError: if no values are supplied.
        TypeError: if a value is not a number.
    """
    if not str(title).strip():
        raise ValueError("Report title must not be blank")
    if not values:
        raise EmptyDataError("No data supplied for the report")
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise TypeError(f"Values must be numbers, got {type(v).__name__}: {v!r}")
        if not math.isfinite(v):
            raise ValueError(f"Values must be finite numbers, got {v}")
    total = sum(values)
    return {"title": title, "count": len(values), "total": total,
            "average": total / len(values), "highest": max(values), "lowest": min(values)}


def read_text_file(path):
    """Return (True, text) on success or (False, friendly message) on failure."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return True, handle.read()
    except FileNotFoundError:
        return False, f"File not found: {path}"
    except (PermissionError, IsADirectoryError):
        return False, f"No permission to read (or it is a folder): {path}"
    except UnicodeDecodeError:
        return False, f"File is not valid UTF-8 text: {path}"
    except OSError as err:
        return False, f"Could not read {path}: {err}"


def safe_int_input(prompt, minimum=None, maximum=None):
    """Keep asking until the user types a whole number inside the allowed range."""
    while True:
        text = input(prompt).strip()
        try:
            number = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number. Try again.")
            continue
        if minimum is not None and number < minimum:
            print(f"  Must be at least {minimum}.")
        elif maximum is not None and number > maximum:
            print(f"  Must be at most {maximum}.")
        else:
            return number


# ======================================================================
#  A - UNDERSTANDING EXCEPTIONS
# ======================================================================
@question(1, "Intentionally raise ZeroDivisionError")
def q1():
    try:
        print(10 / 0)
    except ZeroDivisionError as err:
        print("Caught ZeroDivisionError:", err)
        show_traceback()
    print("(Without try/except the program would stop at the failing line.)")


@question(2, "ValueError from integer conversion")
def q2():
    for text in ("42", "abc", "12.5", ""):
        try:
            print(f"int({text!r}) =", int(text))
        except ValueError as err:
            print(f"int({text!r}) failed -> ValueError: {err}")


@question(3, "Handle an invalid list index (IndexError)")
def q3():
    fruits = ["apple", "banana", "cherry"]
    try:
        print(fruits[5])
    except IndexError as err:
        print(f"IndexError: {err} (valid indexes are 0 to {len(fruits) - 1})")


@question(4, "Handle a missing dictionary key (KeyError)")
def q4():
    student = {"name": "Asha", "age": 20}
    try:
        print(student["city"])
    except KeyError as err:
        print("KeyError: missing key", err)
    print("Alternative without an exception:", student.get("city", "Not available"))


@question(5, "Open a missing file (FileNotFoundError)")
def q5():
    try:
        with open("no_such_file.txt") as handle:
            handle.read()
    except FileNotFoundError as err:
        print("FileNotFoundError:", err)


@question(6, "Syntax error vs runtime exception")
def q6():
    bad_code = "print('Hello'"          # missing closing bracket
    print("1) Syntax error: Python rejects the code BEFORE running any of it.")
    try:
        compile(bad_code, "<example>", "exec")  # kept as text so this file still runs
    except SyntaxError as err:
        print("   SyntaxError:", err.msg, f"(line {err.lineno})")
    print("\n2) Runtime exception: the code is valid, so earlier lines run first.")
    print("   This line runs fine.")
    try:
        print(1 / 0)
    except ZeroDivisionError as err:
        print("   Then the failing line raises ZeroDivisionError:", err)


@question(7, "TypeError and why it occurs")
def q7():
    try:
        print("5" + 3)
    except TypeError as err:
        print("TypeError:", err)
        print("Why: '5' is a string and 3 is an integer. Python will not guess "
              "whether you want text joining or addition.")
    print("Fix 1 (add numbers):", int("5") + 3)
    print("Fix 2 (join text)  :", "5" + str(3))
    try:
        len(123)
    except TypeError as err:
        print("Also a TypeError:", err)


@question(8, "A logical error that raises no exception")
def q8():
    marks = [80, 90, 70]

    def average_wrong(values):
        return sum(values) / (len(values) + 1)   # bug: wrong divisor

    def average_right(values):
        return sum(values) / len(values)

    print("Wrong program output :", round(average_wrong(marks), 2), "(no error, but incorrect)")
    print("Correct output       :", average_right(marks))
    print("Python can't spot logical errors; testing and careful checking can.")


# ======================================================================
#  B - TRY AND EXCEPT
# ======================================================================
@question(9, "Ask for an integer, handle invalid input")
def q9():
    text = input("Enter an integer: ")
    try:
        number = int(text)
        print("You entered:", number)
    except ValueError:
        print(f"'{text}' is not a valid integer.")


@question(10, "Two numbers, handle division by zero")
def q10():
    try:
        a = float(input("First number : "))
        b = float(input("Second number: "))
        print(f"{a:g} / {b:g} = {a / b:g}")
    except ZeroDivisionError:
        print("You cannot divide by zero.")
    except ValueError:
        print("Please enter valid numbers.")


@question(11, "Separate handlers: ValueError and ZeroDivisionError")
def q11():
    try:
        a = int(input("Numerator  : "))
        b = int(input("Denominator: "))
        print("Result:", a / b)
    except ValueError:
        print("Input error: whole numbers only.")
    except ZeroDivisionError:
        print("Math error: the denominator cannot be zero.")


@question(12, "Handle IndexError on a list")
def q12():
    colors = ["red", "green", "blue"]
    for index in (1, 3, -4):
        try:
            print(f"colors[{index}] =", colors[index])
        except IndexError:
            print(f"colors[{index}] -> no such position (list has {len(colors)} items)")


@question(13, "Handle KeyError on a dictionary")
def q13():
    prices = {"pen": 10, "book": 150}
    for item in ("pen", "bag"):
        try:
            print(f"{item}: {prices[item]}")
        except KeyError:
            print(f"{item}: not in the price list")


@question(14, "Catch two exception types in one clause")
def q14():
    samples = ["10", "abc", None]
    for value in samples:
        try:
            print(f"int({value!r}) =", int(value))
        except (ValueError, TypeError) as err:      # a tuple catches either type
            print(f"int({value!r}) failed -> {type(err).__name__}: {err}")


@question(15, "Capture the exception with 'as'")
def q15():
    try:
        {"a": 1}["b"]
    except KeyError as err:
        print("Type   :", type(err).__name__)
        print("Message:", err)
        print("Args   :", err.args)
    try:
        int("x1")
    except ValueError as err:
        print("Message:", err)


@question(16, "Specific handlers, then a general Exception")
def q16():
    def risky(case):
        if case == 1:
            return int("abc")
        if case == 2:
            return 1 / 0
        if case == 3:
            return [1][5]
        return "all good"

    for case in range(4):
        try:
            print(f"Case {case}:", risky(case))
        except ValueError:
            print(f"Case {case}: specific handler -> bad value")
        except ZeroDivisionError:
            print(f"Case {case}: specific handler -> division by zero")
        except Exception as err:   # must come LAST, it matches almost everything
            print(f"Case {case}: general handler -> {type(err).__name__}: {err}")


# ======================================================================
#  C - ELSE AND FINALLY
# ======================================================================
@question(17, "else after a successful conversion")
def q17():
    for text in ("25", "twenty"):
        try:
            number = int(text)
        except ValueError:
            print(f"{text!r}: conversion failed")
        else:                                   # runs only if try had no exception
            print(f"{text!r}: converted OK -> doubled is {number * 2}")


@question(18, "finally always runs")
def q18():
    for divisor in (2, 0):
        try:
            print(f"10 / {divisor} =", 10 / divisor)
        except ZeroDivisionError:
            print("Cannot divide by zero")
        finally:
            print("Calculation attempt finished.\n")


@question(19, "try + except + else + finally together")
def q19():
    def divide_text(a, b):
        try:
            result = int(a) / int(b)
        except ValueError:
            print("  except: not valid integers")
        except ZeroDivisionError:
            print("  except: division by zero")
        else:
            print("  else  : result =", result)
        finally:
            print("  finally: done\n")

    for a, b in (("10", "2"), ("x", "2"), ("5", "0")):
        print(f"divide_text({a!r}, {b!r})")
        divide_text(a, b)


@question(20, "Read a file; always close it (finally)")
def q20():
    with temp_folder() as folder:
        path = folder / "binary.dat"
        path.write_bytes(b"\xff\xfe\x00 not valid UTF-8 text")   # reading it as text fails
        handle = None
        try:
            handle = open(path, "r", encoding="utf-8")
            handle.read()
        except UnicodeDecodeError as err:
            print("Reading failed:", err.reason)
        finally:
            if handle is not None:
                handle.close()
            print("File closed in finally:", handle.closed if handle else "never opened")


@question(21, "Same program using a with statement")
def q21():
    with temp_folder() as folder:
        path = folder / "binary.dat"
        path.write_bytes(b"\xff\xfe\x00 not valid UTF-8 text")
        try:
            with open(path, "r", encoding="utf-8") as handle:   # closes automatically
                handle.read()
        except UnicodeDecodeError as err:
            print("Reading failed:", err.reason)
        print("File closed automatically:", handle.closed)


@question(22, "Show the result only in else")
def q22():
    for a, b in ((20, 4), (7, 0)):
        try:
            result = a / b                 # only the risky step lives in try
        except ZeroDivisionError:
            print(f"{a} / {b}: cannot calculate")
        else:
            print(f"{a} / {b} = {result}")  # shown only when the calculation worked


# ======================================================================
#  D - RAISING EXCEPTIONS
# ======================================================================
@question(23, "Raise ValueError for a negative number")
def q23():
    def check_non_negative(n):
        if n < 0:
            raise ValueError(f"Number must not be negative, got {n}")
        return n

    for n in (5, -3):
        try:
            print("OK:", check_non_negative(n))
        except ValueError as err:
            print("ValueError:", err)


@question(24, "Raise an exception for a zero denominator")
def q24():
    for b in (4, 0):
        try:
            print(f"safe_divide(10, {b}) =", safe_divide(10, b))
        except ZeroDivisionError as err:
            print(f"safe_divide(10, {b}) -> {err}")


@question(25, "Validate a user's age")
def q25():
    def validate_age(age):
        if isinstance(age, bool) or not isinstance(age, int):
            raise TypeError("Age must be a whole number")
        if not 0 <= age <= 120:
            raise ValueError(f"Age must be between 0 and 120, got {age}")
        return age

    for age in (25, -5, 150, "twenty", 18.5):
        try:
            print(f"{age!r}: valid ({validate_age(age)})")
        except (TypeError, ValueError) as err:
            print(f"{age!r}: {type(err).__name__} - {err}")


@question(26, "Validate password length")
def q26():
    def validate_password(password, minimum=8):
        if len(password) < minimum:
            raise ValueError(f"Password must have at least {minimum} characters "
                             f"(got {len(password)})")
        return True

    for pw in ("abc", "SecurePass123"):
        try:
            validate_password(pw)
            print(f"{pw!r}: accepted")
        except ValueError as err:
            print(f"{pw!r}: rejected - {err}")


@question(27, "Raise in a function, handle in the caller")
def q27():
    def get_square_root(n):
        if n < 0:
            raise ValueError("Cannot take the square root of a negative number")
        return math.sqrt(n)

    def calculate_and_report(n):          # the caller decides how to react
        try:
            print(f"sqrt({n}) =", get_square_root(n))
        except ValueError as err:
            print(f"Could not calculate sqrt({n}): {err}")

    calculate_and_report(49)
    calculate_and_report(-9)


@question(28, "Log an error, then re-raise it")
def q28():
    logger = logging.getLogger("demo")
    if not logger.handlers:                     # configure once
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter("LOG %(levelname)s: %(message)s"))
        logger.addHandler(handler)
        logger.propagate = False

    def parse_age(text):
        try:
            return int(text)
        except ValueError:
            logger.error("Could not parse age from %r", text)
            raise                               # bare raise keeps the original exception

    try:
        parse_age("abc")
    except ValueError as err:
        print("Caller still received the original error:", err)


@question(29, "Validate a list of marks")
def q29():
    def validate_marks(marks, low=0, high=100):
        if not marks:
            raise ValueError("Marks list is empty")
        for position, mark in enumerate(marks, start=1):
            if isinstance(mark, bool) or not isinstance(mark, (int, float)):
                raise TypeError(f"Mark #{position} is not a number: {mark!r}")
            if not low <= mark <= high:
                raise ValueError(f"Mark #{position} ({mark}) is outside {low}-{high}")
        return True

    for marks in ([80, 90, 75], [80, 120], [70, "A"], []):
        try:
            validate_marks(marks)
            print(marks, "-> valid")
        except (TypeError, ValueError) as err:
            print(marks, f"-> {type(err).__name__}: {err}")


# ======================================================================
#  E - CUSTOM EXCEPTIONS AND PROPAGATION
# ======================================================================
@question(30, "Custom exception: InvalidAgeError")
def q30():
    def register(age):
        if not 18 <= age <= 60:
            raise InvalidAgeError(f"Age {age} is outside the allowed range 18-60")
        return f"Registered at age {age}"

    for age in (25, 12):
        try:
            print(register(age))
        except InvalidAgeError as err:
            print("InvalidAgeError:", err)
    print("It is also a ValueError:", issubclass(InvalidAgeError, ValueError))


@question(31, "Custom exception: InsufficientBalanceError")
def q31():
    def withdraw_simple(balance, amount):
        if amount > balance:
            raise InsufficientBalanceError("Not enough money in the account")
        return balance - amount

    for amount in (300, 800):
        try:
            print("New balance:", withdraw_simple(500, amount))
        except InsufficientBalanceError as err:
            print("InsufficientBalanceError:", err)


@question(32, "Custom exception with extra information")
def q32():
    try:
        withdraw(balance=500, amount=800)
    except DetailedBalanceError as err:
        print("Message  :", err)
        print("Balance  :", err.balance)
        print("Requested:", err.amount)
        print("Shortfall:", err.shortfall)
        print("Still an InsufficientBalanceError:", isinstance(err, InsufficientBalanceError))


@question(33, "Three nested calls, handled in the outermost")
def q33():
    def level3():
        raise ValueError("problem at level 3")

    def level2():
        level3()

    def level1():
        level2()

    def outermost():
        try:
            level1()
        except ValueError as err:
            print("Handled in outermost():", err)

    outermost()


@question(34, "How an exception propagates")
def q34():
    def level3():
        print("level3: about to fail")
        raise RuntimeError("failure in level3")

    def level2():
        print("level2: calling level3")
        level3()
        print("level2: this line is never reached")

    def level1():
        print("level1: calling level2")
        level2()
        print("level1: this line is never reached either")

    try:
        level1()
    except RuntimeError as err:
        path = [frame.name for frame in traceback.extract_tb(err.__traceback__)]
        print("\nCaught at the top:", err)
        print("The exception travelled through:", " <- ".join(reversed(path[1:])))
        print("level2 and level1 had no handler, so they were skipped.")


@question(35, "Translate an error with raise ... from ...")
def q35():
    class ConfigError(Exception):
        """Application-level error for bad configuration."""

    def read_port(text):
        try:
            return int(text)
        except ValueError as err:
            raise ConfigError(f"Invalid port setting: {text!r}") from err

    try:
        read_port("80a")
    except ConfigError as err:
        print("Application error :", err)
        print("Original cause    :", repr(err.__cause__))


@question(36, "Catching Exception vs a specific exception")
def q36():
    def convert(text):
        return int(txt)         # bug: 'txt' is a typo, so this raises NameError

    print("1) Broad 'except Exception' hides the programming bug:")
    try:
        convert("5")
    except Exception:
        print("   'Invalid number' (misleading! the real problem was a typo)")

    print("\n2) Specific 'except ValueError' lets the bug show itself:")
    try:
        try:
            convert("5")
        except ValueError:
            print("   Invalid number")
    except NameError as err:
        print("   Bug surfaced as NameError:", err)


# ======================================================================
#  F - PRACTICAL APPLICATION
# ======================================================================
@question(37, "Safe integer input (asks until valid)")
def q37():
    age = safe_int_input("Enter your age (1-120): ", minimum=1, maximum=120)
    print("Accepted age:", age)


@question(38, "Division calculator with exception handling")
def q38():
    while True:
        try:
            a = float(input("First number : "))
            b = float(input("Second number: "))
            print(f"{a:g} / {b:g} = {safe_divide(a, b):g}")
        except ValueError:
            print("Error: please enter numbers only.")
        except ZeroDivisionError as err:
            print("Error:", err)
        if input("Calculate again? (y/n): ").strip().lower() != "y":
            break


@question(39, "File reader: missing file, permissions")
def q39():
    with temp_folder() as folder:
        good = folder / "notes.txt"
        good.write_text("Exceptions are fun.\n", encoding="utf-8")
        binary = folder / "image.bin"
        binary.write_bytes(b"\xff\xfe\x00\x01")
        cases = {
            "existing file": good,
            "missing file": folder / "missing.txt",
            "a folder, not a file": folder,
            "non-text file": binary,
        }
        for label, path in cases.items():
            ok, message = read_text_file(path)
            print(f"{label:<22}-> {'OK: ' + message.strip() if ok else message}")
    print("\n(Folders raise IsADirectoryError on Linux/macOS and PermissionError on "
          "Windows; both are handled.)")


@question(40, "Student marks program with validation")
def q40():
    marks = []
    print("Enter marks from 0 to 100. Type 'done' to finish.")
    while True:
        text = input("Mark: ").strip()
        if text.lower() == "done":
            break
        try:
            mark = float(text)
            if not 0 <= mark <= 100:
                raise ValueError("outside the range 0-100")
        except ValueError as err:
            reason = str(err) if "range" in str(err) else "not a number"
            print(f"  Rejected {text!r}: {reason}")
            continue
        marks.append(mark)
    try:
        summary = report_summary("Student marks", *marks)
    except EmptyDataError:
        print("No valid marks were entered.")
    else:
        print(f"Marks: {marks}")
        print(f"Total {summary['total']:g} | Average {summary['average']:.2f} | "
              f"Highest {summary['highest']:g} | Lowest {summary['lowest']:g}")


@question(41, "Bank withdrawal with custom exception")
def q41():
    balance = 1000
    for amount in (300, 900, -50, "abc"):
        try:
            balance = withdraw(balance, amount)
            print(f"Withdrew {amount}. New balance: {balance}")
        except DetailedBalanceError as err:
            print(f"Declined: {err}")
        except ValueError as err:
            print(f"Invalid request ({amount!r}): {err}")


CALC_ERRORS = '''
# calculator/errors.py - the application's own exceptions
class CalculatorError(Exception):
    """Base class for all calculator problems."""

class InvalidNumberError(CalculatorError):
    pass

class InvalidOperatorError(CalculatorError):
    pass

class DivisionByZeroError(CalculatorError):
    pass
'''

CALC_OPERATIONS = '''
# calculator/operations.py - logic only, no input() or print()
from .errors import DivisionByZeroError

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b

def divide(a, b):
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero")
    return a / b

OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}
'''

CALC_VALIDATION = '''
# calculator/validation.py - turns raw text into safe values
from .errors import InvalidNumberError, InvalidOperatorError
from .operations import OPERATIONS

def parse_number(text):
    try:
        return float(text)
    except ValueError as err:
        raise InvalidNumberError(f"'{text}' is not a number") from err

def validate_operator(symbol):
    if symbol not in OPERATIONS:
        raise InvalidOperatorError(f"Unknown operator '{symbol}' (use + - * /)")
'''

CALC_UI = '''
# calculator/ui.py - the only module that talks to the user
from .errors import CalculatorError
from .operations import OPERATIONS
from .validation import parse_number, validate_operator

def run_calculator():
    print("Calculator (q = quit)")
    while True:
        symbol = input("Operator: ").strip()
        if symbol == "q":
            print("Bye!")
            break
        try:
            validate_operator(symbol)
            a = parse_number(input("First number : "))
            b = parse_number(input("Second number: "))
            print(f"Result: {OPERATIONS[symbol](a, b):g}")
        except CalculatorError as err:       # one handler for every calculator problem
            print("Error:", err)
'''

CALC_MAIN = '''
from calculator.ui import run_calculator

def main():
    run_calculator()

if __name__ == "__main__":
    main()
'''


@question(42, "Modular calculator with exception handling")
def q42():
    files = {
        "calculator/__init__.py": "",
        "calculator/errors.py": CALC_ERRORS,
        "calculator/operations.py": CALC_OPERATIONS,
        "calculator/validation.py": CALC_VALIDATION,
        "calculator/ui.py": CALC_UI,
        "main.py": CALC_MAIN,
    }
    with temp_folder() as base:
        for rel, content in files.items():
            path = base / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")
        for rel in ("calculator/errors.py", "calculator/validation.py", "calculator/ui.py"):
            print(f"--- {rel} ---")
            print((base / rel).read_text(encoding="utf-8").rstrip(), "\n")
        session = "+\n2\n3\n/\n8\n0\n%\n+\nabc\n/\n9\n3\nq\n"
        print("$ python main.py   (scripted: 2+3, 8/0, bad operator %, bad number abc, 9/3)")
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
        result = subprocess.run([sys.executable, "main.py"], cwd=base, input=session,
                                capture_output=True, text=True, encoding="utf-8",
                                errors="replace", env=env, timeout=60)
        print((result.stdout + result.stderr).rstrip())


@question(43, "Report summary rejecting bad data")
def q43():
    cases = [
        ("Valid data", ("Sales", 120, 80.5, 99)),
        ("No values", ("Sales",)),
        ("Text value", ("Sales", 10, "ten")),
        ("Boolean value", ("Sales", 10, True)),
        ("NaN value", ("Sales", 10, float("nan"))),
        ("Blank title", ("   ", 1, 2)),
    ]
    for label, args in cases:
        try:
            result = report_summary(*args)
            print(f"{label:<14}OK -> avg {result['average']:.2f}, "
                  f"high {result['highest']}, low {result['lowest']}")
        except (EmptyDataError, TypeError, ValueError) as err:
            print(f"{label:<14}{type(err).__name__}: {err}")


@question(44, "Test cases: successful and failing inputs")
def q44():
    class TestPrograms(unittest.TestCase):
        # ---- safe_divide ----
        def test_divide_success(self):
            self.assertEqual(safe_divide(10, 4), 2.5)

        def test_divide_by_zero(self):
            with self.assertRaises(ZeroDivisionError):
                safe_divide(1, 0)

        # ---- withdraw ----
        def test_withdraw_success(self):
            self.assertEqual(withdraw(1000, 300), 700)

        def test_withdraw_too_much(self):
            with self.assertRaises(InsufficientBalanceError) as ctx:
                withdraw(100, 250)
            self.assertEqual(ctx.exception.shortfall, 150)

        def test_withdraw_invalid_amount(self):
            with self.assertRaises(ValueError):
                withdraw(100, -5)

        # ---- report_summary ----
        def test_report_success(self):
            result = report_summary("Test", 10, 20, 30)
            self.assertEqual(result["average"], 20)
            self.assertEqual(result["highest"], 30)

        def test_report_empty(self):
            with self.assertRaises(EmptyDataError):
                report_summary("Test")

        def test_report_non_numeric(self):
            with self.assertRaises(TypeError):
                report_summary("Test", 1, "two")

        def test_report_blank_title(self):
            with self.assertRaises(ValueError):
                report_summary("  ", 1)

        # ---- read_text_file ----
        def test_read_missing_file(self):
            ok, message = read_text_file("definitely_missing.txt")
            self.assertFalse(ok)
            self.assertIn("not found", message)

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestPrograms)
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
    print(f"Ran {result.testsRun} tests - "
          f"{'all passed' if result.wasSuccessful() else 'some FAILED'}.")


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 56)
    print("        Python Exception Handling Practice")
    print("=" * 56)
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
            print("Please enter a number from 1 to 44.")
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