"""practice.py - Day 29: type hints, dataclasses and testing (all 15 tasks in ONE file).

   1 Type hints on existing functions       9 Test a Student class
   2 Typed calculator                       10 Parametrized tests with pytest
   3 Student dataclass                      11 Test file handling
   4 Product dataclass                      12 Test a JSON converter
   5 Expense dataclass                      13 Frozen dataclass
   6 TypedDict (employee)                   14 Dataclass serialization
   7 Generic function                       15 Mini tested application (inventory manager)
   8 Unit test a calculator

HOW TO RUN
  python practice.py                       menu: type 1-15, m = menu, t = run ALL tests, 0 = exit
  python -m unittest -v practice           run every unittest test in this file
  python -m pip install pytest             needed only for Task 10
  python -m pytest -v practice.py          run all tests with pytest (includes the parametrized ones)
  python -m pip install mypy               optional static type check:  python -m mypy practice.py

In a multi-file project the "module" code and the "test" code would live in separate files; here each
task keeps its module code and its tests in clearly marked sections of this one file.
Needs Python 3.9 or newer.
"""
from __future__ import annotations

import importlib.util
import inspect
import io
import json
import math
import re
import subprocess
import sys
import tempfile
import unittest
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import FrozenInstanceError, asdict, dataclass, field, replace
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, ClassVar, Optional, TypedDict, TypeVar, Union, get_args, get_origin, get_type_hints

try:                                    # pytest is only needed for Task 10
    import pytest
except ImportError:
    pytest = None                       # type: ignore[assignment]

TASKS: dict[int, tuple[str, Callable[[], None]]] = {}


def task(number: int, title: str) -> Callable[[Callable[[], None]], Callable[[], None]]:
    def register(func: Callable[[], None]) -> Callable[[], None]:
        TASKS[number] = (title, func)
        return func
    return register


def attempt(label: str, action: Callable[[], object]) -> None:
    """Run action() and print its result or the exception it raised."""
    try:
        result = action()
        print(f"  OK     {label}" + (f" -> {result}" if result is not None else ""))
    except Exception as err:
        print(f"  ERROR  {label} -> {type(err).__name__}: {err}")


def check(label: str, condition: bool) -> None:
    print(f"  {'PASS' if condition else 'FAIL'}  {label}")


def run_unittests(*case_classes: type[unittest.TestCase]) -> bool:
    """Run the given TestCase classes inside this process and print a compact report."""
    suite = unittest.TestSuite()
    for case in case_classes:
        suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(case))
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    lines = [line for line in stream.getvalue().splitlines() if line.strip()]
    for line in lines[-70:]:
        print("   ", line.replace("(practice.", "(").replace("__main__.", ""))
    ok = result.wasSuccessful()
    print(f"  -> {'all ' + str(result.testsRun) + ' tests passed' if ok else 'some tests FAILED'}")
    return ok


# ======================================================================
#  A RUNTIME CHECKER: does a value really match its annotation?
#  (Python does not enforce annotations; this helper lets us test our own. mypy checks them statically.)
# ======================================================================
def matches_type(value: object, hint: object) -> bool:
    if hint is Any:
        return True
    if hint is None or hint is type(None):
        return value is None
    origin, args = get_origin(hint), get_args(hint)
    if origin is Union:
        return any(matches_type(value, option) for option in args)
    if origin is None:
        if hasattr(hint, "__required_keys__"):                       # a TypedDict class
            return isinstance(value, dict) and all(
                key in value and matches_type(value[key], expected)
                for key, expected in get_type_hints(hint).items() if key in hint.__required_keys__)
        if hint is float:                                            # PEP 484: an int is acceptable where float is expected
            return isinstance(value, (int, float)) and not isinstance(value, bool)
        if hint is int:
            return isinstance(value, int) and not isinstance(value, bool)
        return isinstance(value, hint) if isinstance(hint, type) else True
    if origin in (list, set, frozenset) or origin is Sequence or origin is Iterable:
        if not isinstance(value, origin):
            return False
        return all(matches_type(item, args[0]) for item in value) if args else True
    if origin is dict or origin is Mapping:
        return isinstance(value, origin) and all(
            matches_type(k, args[0]) and matches_type(v, args[1]) for k, v in value.items())
    if origin is tuple:
        if not isinstance(value, tuple):
            return False
        if len(args) == 2 and args[1] is Ellipsis:
            return all(matches_type(item, args[0]) for item in value)
        return len(value) == len(args) and all(matches_type(i, a) for i, a in zip(value, args))
    return isinstance(value, origin) if isinstance(origin, type) else True


def verify_annotations(func: Callable[..., object], *args: object, **kwargs: object) -> bool:
    """Call func and report whether its arguments and result match the annotations."""
    hints = get_type_hints(func)
    bound = inspect.signature(func).bind(*args, **kwargs)
    bound.apply_defaults()
    problems = [f"argument {name}={value!r} is not {hints[name]}"
                for name, value in bound.arguments.items() if name in hints and not matches_type(value, hints[name])]
    result = func(*args, **kwargs)
    if not matches_type(result, hints.get("return", Any)):
        problems.append(f"returned {result!r}, which is not {hints.get('return')}")
    shown = ", ".join(repr(a) for a in args)
    print(f"  {'OK      ' if not problems else 'MISMATCH'} {func.__name__}({shown})" + "".join(f"\n             {p}" for p in problems))
    return not problems


def clean_signature(func: Callable[..., object]) -> str:
    return f"{func.__name__}{str(inspect.signature(func)).replace(chr(39), '')}"


# ======================================================================
#  TASK 1 - TYPE HINTS ON EXISTING FUNCTIONS
# ======================================================================
# Before (untyped, from earlier days):         After (typed, below):
#   def average(numbers): ...                    def average(numbers: Sequence[float]) -> Optional[float]
#   def word_count(text): ...                    def word_count(text: str) -> dict[str, int]
def average(numbers: Sequence[float]) -> Optional[float]:
    """Mean of the numbers. Returns None for an empty sequence, so the return type must say Optional."""
    return sum(numbers) / len(numbers) if numbers else None


def word_count(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in re.findall(r"[a-z']+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))


def find_emails(text: str) -> list[str]:
    return re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", text)


def read_port(environ: Mapping[str, str], default: int = 8000) -> int:
    value = environ.get("APP_PORT")
    return int(value) if value else default


def print_report(rows: Iterable[tuple[str, float]]) -> None:
    """Prints a table and returns nothing, so the return annotation is None."""
    for name, value in rows:
        print(f"    {name:<10}{value:>8.2f}")


# Two functions whose annotations are WRONG on purpose, to show what the checker (and mypy) catch.
def average_wrong(numbers: Sequence[float]) -> float:
    return sum(numbers) / len(numbers) if numbers else None  # type: ignore[return-value]


def word_count_wrong(text: str) -> list[str]:
    return word_count(text)  # type: ignore[return-value]


@task(1, "Type hints on existing functions")
def task1() -> None:
    print("Six functions with parameter, return and collection annotations:")
    for func in (average, word_count, is_prime, find_emails, read_port, print_report):
        print(" ", clean_signature(func))
    print("\nDo the annotations describe what the functions really do? (calls with real data)")
    verify_annotations(average, [80, 90, 75.5])
    verify_annotations(average, [])
    verify_annotations(word_count, "the cat and the hat")
    verify_annotations(is_prime, 97)
    verify_annotations(find_emails, "mail a@b.com or c.d@e.org")
    verify_annotations(read_port, {"APP_PORT": "9000"})
    verify_annotations(read_port, {})
    verify_annotations(print_report, [("Maths", 88.0), ("Physics", 92.5)])
    print("\nWrong annotations are caught:")
    verify_annotations(average_wrong, [])
    verify_annotations(word_count_wrong, "a b a")
    print("\nLessons:")
    print("  - A function that can return None needs Optional[...] in its return annotation (see average).")
    print("  - A function that only prints returns None; annotate it -> None.")
    print("  - Use collection types with element types: list[str], dict[str, int], tuple[str, float].")
    print("  - Prefer Sequence / Mapping / Iterable for parameters you only read: they accept more argument types.")
    print("  - Python ignores annotations at run time; a static checker such as mypy reports mistakes before you run the code.")


# ======================================================================
#  TASK 2 - TYPED CALCULATOR
# ======================================================================
Number = Union[int, float]          # a type alias: "an int or a float"


def _require_number(value: object, name: str) -> None:
    """Reject bool, text, None, nan and inf. (bool is a subclass of int, so it needs its own check.)"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be an int or float, not {type(value).__name__}")
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")


def add(a: Number, b: Number) -> Number:
    _require_number(a, "a")
    _require_number(b, "b")
    return a + b


def subtract(a: Number, b: Number) -> Number:
    _require_number(a, "a")
    _require_number(b, "b")
    return a - b


def multiply(a: Number, b: Number) -> Number:
    _require_number(a, "a")
    _require_number(b, "b")
    return a * b


def divide(a: Number, b: Number) -> float:
    """True division. Always returns a float (10 / 5 == 2.0). Raises ZeroDivisionError when b is zero."""
    _require_number(a, "a")
    _require_number(b, "b")
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def modulus(a: Number, b: Number) -> Number:
    """Remainder with Python's rule: the result has the same sign as b (-7 % 3 == 2)."""
    _require_number(a, "a")
    _require_number(b, "b")
    if b == 0:
        raise ZeroDivisionError("Cannot take a modulus by zero")
    return a % b


OPERATIONS: dict[str, Callable[[Number, Number], Number]] = {
    "add": add, "subtract": subtract, "multiply": multiply, "divide": divide, "modulus": modulus,
}


def calculate(operation: str, a: Number, b: Number) -> Number:
    """Look up an operation by name and apply it."""
    try:
        function = OPERATIONS[operation.strip().lower()]
    except KeyError:
        raise ValueError(f"Unknown operation {operation!r}. Choose from: {', '.join(OPERATIONS)}") from None
    return function(a, b)


@task(2, "Typed calculator")
def task2() -> None:
    print("Annotations:")
    for func in (add, subtract, multiply, divide, modulus):
        print(" ", clean_signature(func))
    print()
    attempt("add(2, 3)", lambda: add(2, 3))
    attempt("subtract(10, 2.5)", lambda: subtract(10, 2.5))
    attempt("multiply(4, 5)", lambda: multiply(4, 5))
    attempt("divide(10, 4)", lambda: divide(10, 4))
    attempt("modulus(17, 5)", lambda: modulus(17, 5))
    attempt("divide(1, 0)", lambda: divide(1, 0))
    attempt("modulus(1, 0)", lambda: modulus(1, 0))
    attempt("add('1', 2)", lambda: add("1", 2))      # type: ignore[arg-type]
    check("divide() really returns a float, as annotated", verify_annotations(divide, 10, 5))
    print("\nDivision by zero raises ZeroDivisionError with a clear message instead of returning a fake value.")
    print("Try your own (blank to stop), for example:  divide 10 4")
    while True:
        parts = input("calc> ").split()
        if not parts:
            break
        try:
            if len(parts) != 3:
                raise ValueError("type: OPERATION NUMBER NUMBER (add, subtract, multiply, divide, modulus)")
            values = [float(p) if "." in p else int(p) for p in parts[1:]]
            print("  ", calculate(parts[0], values[0], values[1]))
        except (ValueError, TypeError, ZeroDivisionError) as err:
            print("   Error:", err)


# ======================================================================
#  TASK 8 - UNIT TEST A CALCULATOR (unittest)
# ======================================================================
class TestCalcPositive(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(6, 7), 42)

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)

    def test_divide_returns_float_even_when_exact(self):
        result = divide(10, 5)
        self.assertEqual(result, 2.0)
        self.assertIsInstance(result, float)

    def test_modulus(self):
        self.assertEqual(modulus(10, 3), 1)


class TestCalcNegative(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(-2, -3), -5)
        self.assertEqual(add(-2, 3), 1)

    def test_subtract(self):
        self.assertEqual(subtract(-2, -3), 1)

    def test_multiply(self):
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(-2, -3), 6)

    def test_divide(self):
        self.assertEqual(divide(-9, 3), -3.0)
        self.assertEqual(divide(-9, -3), 3.0)

    def test_modulus_follows_the_sign_of_the_divisor(self):
        self.assertEqual(modulus(-7, 3), 2)
        self.assertEqual(modulus(7, -3), -2)


class TestCalcZero(unittest.TestCase):
    def test_add_and_subtract_zero(self):
        self.assertEqual(add(0, 5), 5)
        self.assertEqual(subtract(5, 0), 5)
        self.assertEqual(subtract(0, 5), -5)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(0, 99), 0)
        self.assertEqual(multiply(-4, 0), 0)

    def test_zero_divided_by_a_number(self):
        self.assertEqual(divide(0, 5), 0.0)

    def test_zero_modulus(self):
        self.assertEqual(modulus(0, 5), 0)


class TestCalcDecimalValues(unittest.TestCase):
    def test_add_uses_almost_equal_because_of_floating_point(self):
        self.assertNotEqual(add(0.1, 0.2), 0.3)          # the classic floating-point surprise
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_subtract(self):
        self.assertAlmostEqual(subtract(1.5, 0.25), 1.25)

    def test_multiply(self):
        self.assertAlmostEqual(multiply(1.5, 2), 3.0)
        self.assertAlmostEqual(multiply(0.1, 3), 0.3)

    def test_divide(self):
        self.assertAlmostEqual(divide(1, 3), 0.333333, places=5)

    def test_modulus(self):
        self.assertAlmostEqual(modulus(5.5, 2), 1.5)


class TestCalcDivisionByZero(unittest.TestCase):
    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

    def test_divide_zero_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(0, 0)

    def test_divide_by_float_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0.0)

    def test_message_is_clear(self):
        with self.assertRaisesRegex(ZeroDivisionError, "Cannot divide by zero"):
            divide(5, 0)

    def test_modulus_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            modulus(5, 0)


class TestCalcInvalidInput(unittest.TestCase):
    def test_text_is_rejected(self):
        with self.assertRaises(TypeError):
            add("1", 2)

    def test_bool_is_rejected(self):
        with self.assertRaises(TypeError):
            add(True, 1)

    def test_none_is_rejected(self):
        with self.assertRaises(TypeError):
            multiply(None, 3)

    def test_nan_and_infinity_are_rejected(self):
        with self.assertRaises(ValueError):
            add(float("nan"), 1)
        with self.assertRaises(ValueError):
            add(float("inf"), 1)


class TestCalcDispatcher(unittest.TestCase):
    def test_operation_names_are_case_insensitive(self):
        self.assertEqual(calculate("ADD", 2, 3), 5)
        self.assertEqual(calculate(" modulus ", 7, 4), 3)

    def test_unknown_operation(self):
        with self.assertRaises(ValueError):
            calculate("power", 2, 3)

    def test_errors_pass_through(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("divide", 1, 0)


CALCULATOR_TESTS = (TestCalcPositive, TestCalcNegative, TestCalcZero, TestCalcDecimalValues,
                    TestCalcDivisionByZero, TestCalcInvalidInput, TestCalcDispatcher)


@task(8, "Unit test a calculator")
def task8() -> None:
    print("Tests: positive, negative, zero, decimal values, division by zero and invalid input.")
    run_unittests(*CALCULATOR_TESTS)


# ======================================================================
#  TASK 3 - STUDENT DATACLASS
# ======================================================================
def _clean_text(value: object, field_name: str) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{field_name} must be text, not {type(value).__name__}")
    cleaned = " ".join(value.split())
    if not cleaned:
        raise ValueError(f"{field_name} cannot be empty")
    return cleaned


def _whole_number(value: object, field_name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{field_name} must be an int, not {type(value).__name__}")
    return value


def _check_mark(mark: object) -> None:
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise TypeError(f"A mark must be a number, not {type(mark).__name__}")
    if not math.isfinite(mark) or not 0 <= mark <= Student.MAX_MARK:
        raise ValueError(f"A mark must be between 0 and {Student.MAX_MARK:g} (got {mark})")


@dataclass
class Student:
    student_id: int
    name: str
    course: str
    marks: list[float] = field(default_factory=list)

    PASS_MARK: ClassVar[float] = 40.0       # class-level constants are NOT dataclass fields
    MAX_MARK: ClassVar[float] = 100.0

    def __post_init__(self) -> None:
        if _whole_number(self.student_id, "student_id") <= 0:
            raise ValueError(f"student_id must be positive (got {self.student_id})")
        self.name = _clean_text(self.name, "name")
        self.course = _clean_text(self.course, "course")
        if not isinstance(self.marks, (list, tuple)):
            raise TypeError("marks must be a list of numbers")
        for mark in self.marks:
            _check_mark(mark)
        self.marks = list(self.marks)         # a private copy, so the caller's list cannot change ours

    def add_mark(self, mark: float) -> None:
        _check_mark(mark)
        self.marks.append(mark)

    def average_marks(self) -> Optional[float]:
        """The mean mark, or None when there are no marks yet (an average of nothing is undefined)."""
        return sum(self.marks) / len(self.marks) if self.marks else None

    def has_passed(self) -> bool:
        """True when the average reaches PASS_MARK. A student with no marks has not passed."""
        mean = self.average_marks()
        return mean is not None and mean >= self.PASS_MARK

    def result(self) -> str:
        if not self.marks:
            return "No marks"
        return "Pass" if self.has_passed() else "Fail"


@task(3, "Student dataclass")
def task3() -> None:
    student = Student(101, "Asha Rao", "Physics", [80, 92.5, 71])
    print(student)
    print(f"  average: {student.average_marks():.2f} | passed: {student.has_passed()} | result: {student.result()}")
    print("  The dataclass gave us __init__, __repr__ and __eq__ automatically.")
    print("\nValidation:")
    attempt("Student(0, 'A', 'X')", lambda: Student(0, "A", "X"))
    attempt("Student('7', 'A', 'X')", lambda: Student("7", "A", "X"))        # type: ignore[arg-type]
    attempt("Student(1, '  ', 'X')", lambda: Student(1, "  ", "X"))
    attempt("Student(1, 'A', 'X', [50, 120])", lambda: Student(1, "A", "X", [50, 120]))
    attempt("Student(1, 'A', 'X', ['90'])", lambda: Student(1, "A", "X", ["90"]))   # type: ignore[list-item]
    print("\nEmpty marks:")
    empty = Student(2, "Ravi", "Maths")
    print(f"  average: {empty.average_marks()} | passed: {empty.has_passed()} | result: {empty.result()}")
    check("each student gets its own marks list (default_factory)", Student(3, "A", "X").marks is not Student(4, "B", "X").marks)
    print("\nNote: a dataclass is not magic validation. __post_init__ checks values at creation;")
    print("add_mark() checks later additions. (student.marks.append(500) would still bypass the check.)")


# ======================================================================
#  TASK 9 - TEST A STUDENT CLASS (unittest)
# ======================================================================
def make_test_student(**overrides: Any) -> Student:
    values: dict[str, Any] = {"student_id": 1, "name": "Asha Rao", "course": "Physics", "marks": [80, 90, 70]}
    values.update(overrides)
    return Student(**values)


class TestStudentAverage(unittest.TestCase):
    def test_correct_average(self):
        self.assertEqual(make_test_student(marks=[80, 90, 70]).average_marks(), 80.0)

    def test_average_with_decimals(self):
        self.assertAlmostEqual(make_test_student(marks=[50.5, 60.25]).average_marks(), 55.375)

    def test_single_mark(self):
        self.assertEqual(make_test_student(marks=[67]).average_marks(), 67.0)

    def test_average_after_add_mark(self):
        student = make_test_student(marks=[60])
        student.add_mark(80)
        self.assertEqual(student.average_marks(), 70.0)


class TestStudentEmptyMarks(unittest.TestCase):
    def test_default_marks_are_empty(self):
        self.assertEqual(Student(1, "Ravi", "Maths").marks, [])

    def test_average_of_nothing_is_none(self):
        self.assertIsNone(make_test_student(marks=[]).average_marks())

    def test_no_marks_means_not_passed(self):
        student = make_test_student(marks=[])
        self.assertFalse(student.has_passed())
        self.assertEqual(student.result(), "No marks")

    def test_two_students_do_not_share_the_default_list(self):
        first_student, second_student = Student(1, "A", "X"), Student(2, "B", "X")
        first_student.add_mark(50)
        self.assertEqual(second_student.marks, [])


class TestStudentInvalidMarks(unittest.TestCase):
    def test_mark_above_maximum(self):
        with self.assertRaises(ValueError):
            make_test_student(marks=[50, 101])

    def test_negative_mark(self):
        with self.assertRaises(ValueError):
            make_test_student(marks=[-1])

    def test_boundaries_are_allowed(self):
        self.assertEqual(make_test_student(marks=[0, 100]).average_marks(), 50.0)

    def test_text_mark(self):
        with self.assertRaises(TypeError):
            make_test_student(marks=["90"])

    def test_bool_mark(self):
        with self.assertRaises(TypeError):
            make_test_student(marks=[True])

    def test_nan_mark(self):
        with self.assertRaises(ValueError):
            make_test_student(marks=[float("nan")])

    def test_add_mark_validates_and_keeps_the_old_marks(self):
        student = make_test_student(marks=[70])
        with self.assertRaises(ValueError):
            student.add_mark(500)
        self.assertEqual(student.marks, [70])

    def test_marks_must_be_a_list(self):
        with self.assertRaises(TypeError):
            make_test_student(marks=75)


class TestStudentInvalidId(unittest.TestCase):
    def test_zero(self):
        with self.assertRaises(ValueError):
            make_test_student(student_id=0)

    def test_negative(self):
        with self.assertRaises(ValueError):
            make_test_student(student_id=-5)

    def test_text(self):
        with self.assertRaises(TypeError):
            make_test_student(student_id="101")

    def test_float(self):
        with self.assertRaises(TypeError):
            make_test_student(student_id=3.5)

    def test_bool(self):
        with self.assertRaises(TypeError):
            make_test_student(student_id=True)

    def test_none(self):
        with self.assertRaises(TypeError):
            make_test_student(student_id=None)


class TestStudentNameAndCourse(unittest.TestCase):
    def test_blank_name(self):
        with self.assertRaises(ValueError):
            make_test_student(name="   ")

    def test_name_is_tidied(self):
        self.assertEqual(make_test_student(name="  Asha   Rao ").name, "Asha Rao")

    def test_non_text_name(self):
        with self.assertRaises(TypeError):
            make_test_student(name=123)

    def test_blank_course(self):
        with self.assertRaises(ValueError):
            make_test_student(course="")


class TestStudentPassFail(unittest.TestCase):
    def test_pass(self):
        student = make_test_student(marks=[60, 70])
        self.assertTrue(student.has_passed())
        self.assertEqual(student.result(), "Pass")

    def test_fail(self):
        student = make_test_student(marks=[20, 30])
        self.assertFalse(student.has_passed())
        self.assertEqual(student.result(), "Fail")

    def test_exactly_at_the_pass_mark_passes(self):
        self.assertTrue(make_test_student(marks=[40, 40]).has_passed())

    def test_just_below_the_pass_mark_fails(self):
        self.assertFalse(make_test_student(marks=[39.9]).has_passed())


class TestStudentDataclassBehaviour(unittest.TestCase):
    def test_equality_compares_fields(self):
        self.assertEqual(make_test_student(), make_test_student())
        self.assertNotEqual(make_test_student(), make_test_student(student_id=2))

    def test_constructor_copies_the_marks_list(self):
        original = [50, 60]
        student = make_test_student(marks=original)
        original.append(100)
        self.assertEqual(student.marks, [50, 60])


STUDENT_TESTS = (TestStudentAverage, TestStudentEmptyMarks, TestStudentInvalidMarks, TestStudentInvalidId,
                 TestStudentNameAndCourse, TestStudentPassFail, TestStudentDataclassBehaviour)


@task(9, "Test a Student class")
def task9() -> None:
    print("Tests: average, empty marks, invalid marks, invalid student ID, pass/fail.")
    run_unittests(*STUDENT_TESTS)


# ======================================================================
#  TASK 4 - PRODUCT DATACLASS
# ======================================================================
class InsufficientStockError(ValueError):
    """A stock change would make the quantity negative."""


@dataclass
class Product:
    product_id: int
    name: str
    price: Decimal
    quantity: int
    category: str

    def __post_init__(self) -> None:
        if _whole_number(self.product_id, "product_id") <= 0:
            raise ValueError("product_id must be positive")
        self.name = _clean_text(self.name, "name")
        self.category = _clean_text(self.category, "category")
        if isinstance(self.price, int) and not isinstance(self.price, bool):
            self.price = Decimal(self.price)
        if not isinstance(self.price, Decimal):
            raise TypeError("price must be a Decimal such as Decimal('9.99') (floats are not exact)")
        if not self.price.is_finite() or self.price <= 0:
            raise ValueError("price must be greater than zero")
        if self.price != self.price.quantize(Decimal("0.01")):
            raise ValueError("price can have at most 2 decimal places")
        if _whole_number(self.quantity, "quantity") < 0:
            raise ValueError("quantity cannot be negative")

    def total_value(self) -> Decimal:
        """Price multiplied by the quantity in stock."""
        return self.price * self.quantity

    def update_stock(self, change: int) -> int:
        """Add (positive) or remove (negative) stock. Returns the new quantity."""
        new_quantity = self.quantity + _whole_number(change, "change")
        if new_quantity < 0:
            raise InsufficientStockError(
                f"Cannot remove {-change} of '{self.name}': only {self.quantity} in stock")
        self.quantity = new_quantity
        return self.quantity


@task(4, "Product dataclass")
def task4() -> None:
    pen = Product(1, "Pen", Decimal("10.50"), 40, "Stationery")
    print(pen)
    print("  total value:", pen.total_value())
    attempt("update_stock(+10)", lambda: pen.update_stock(10))
    attempt("update_stock(-25)", lambda: pen.update_stock(-25))
    attempt("update_stock(-100)", lambda: pen.update_stock(-100))
    print("  quantity now:", pen.quantity, "| total value:", pen.total_value())
    print("\nValidation:")
    attempt("price as float", lambda: Product(2, "X", 9.99, 1, "C"))             # type: ignore[arg-type]
    attempt("negative quantity", lambda: Product(2, "X", Decimal("9.99"), -1, "C"))
    attempt("price with 3 decimals", lambda: Product(2, "X", Decimal("9.999"), 1, "C"))
    check("InsufficientStockError is a ValueError", issubclass(InsufficientStockError, ValueError))
    print("\nDecimal is used for money because 0.1 + 0.2 != 0.3 with floats.")


# ======================================================================
#  TASK 5 - EXPENSE DATACLASS
# ======================================================================
@dataclass
class Expense:
    expense_id: int
    title: str
    amount: Decimal
    category: str
    expense_date: date
    tags: list[str] = field(default_factory=list)       # a NEW list for every object

    def __post_init__(self) -> None:
        if isinstance(self.expense_id, bool) or not isinstance(self.expense_id, int) or self.expense_id <= 0:
            raise ValueError("expense_id must be a positive int")
        for name in ("title", "category"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty text")
            setattr(self, name, " ".join(value.split()))
        if not isinstance(self.amount, Decimal) or not self.amount.is_finite() or self.amount <= 0:
            raise ValueError("amount must be a Decimal greater than zero")
        if not isinstance(self.expense_date, date):
            raise TypeError("expense_date must be a date")
        if not isinstance(self.tags, list) or not all(isinstance(t, str) and t.strip() for t in self.tags):
            raise ValueError("tags must be a list of non-empty text")
        self.tags = list(dict.fromkeys(t.strip().lower() for t in self.tags))     # tidy copy: lower-case, no duplicates


@task(5, "Expense dataclass (default_factory)")
def task5() -> None:
    groceries = Expense(1, "Groceries", Decimal("450.50"), "Food", date(2026, 12, 2), ["weekly", "Home"])
    metro = Expense(2, "Metro card", Decimal("120"), "Travel", date(2026, 12, 3))
    print(groceries)
    print(metro)
    metro.tags.append("commute")
    check("tags default to a separate empty list per object", groceries.tags == ["weekly", "home"] and metro.tags == ["commute"])
    print("\nWhy default_factory? A plain list default is shared, so dataclasses refuse it:")
    try:
        @dataclass
        class Broken:
            tags: list[str] = []                          # type: ignore[assignment]
    except ValueError as err:
        print("  ValueError:", err)
    print("\nValidation:")
    attempt("amount = 0", lambda: Expense(3, "X", Decimal("0"), "C", date.today()))
    attempt("amount = -5", lambda: Expense(3, "X", Decimal("-5"), "C", date.today()))
    attempt("amount as float", lambda: Expense(3, "X", 9.5, "C", date.today()))      # type: ignore[arg-type]
    attempt("empty title", lambda: Expense(3, " ", Decimal("5"), "C", date.today()))
    attempt("date as text", lambda: Expense(3, "X", Decimal("5"), "C", "2026-12-24"))  # type: ignore[arg-type]


# ======================================================================
#  TASK 6 - TYPED DICTIONARY
# ======================================================================
class _EmployeeRequired(TypedDict):
    employee_id: int
    name: str
    department: str
    salary: float


class Employee(_EmployeeRequired, total=False):      # total=False: the keys below are optional
    email: str


def format_employee_summary(employee: Employee) -> str:
    lines = [f"Employee #{employee['employee_id']}: {employee['name']}",
             f"  Department : {employee['department']}",
             f"  Salary     : {employee['salary']:,.2f}"]
    if "email" in employee:
        lines.append(f"  Email      : {employee['email']}")
    return "\n".join(lines)


def print_employee_summary(employee: Employee) -> None:
    print(format_employee_summary(employee))


def validate_employee(data: Mapping[str, object]) -> Employee:
    """Check an untrusted dictionary (for example from JSON) against the Employee structure."""
    hints = get_type_hints(Employee)
    problems = [f"missing key '{key}'" for key in sorted(Employee.__required_keys__) if key not in data]
    problems += [f"unknown key '{key}'" for key in data if key not in hints]
    problems += [f"'{key}' should be {hints[key].__name__}, got {type(value).__name__}"
                 for key, value in data.items() if key in hints and not matches_type(value, hints[key])]
    if not problems and float(data["salary"]) <= 0:      # type: ignore[arg-type]
        problems.append("'salary' must be positive")
    if problems:
        raise ValueError("Invalid employee: " + "; ".join(problems))
    return Employee(**data)                              # type: ignore[typeddict-item]


@task(6, "TypedDict (employee)")
def task6() -> None:
    employee: Employee = {"employee_id": 7, "name": "Meena Iyer", "department": "Engineering", "salary": 90000.0}
    print_employee_summary(employee)
    with_email: Employee = {**employee, "email": "meena@example.com"}
    print_employee_summary(with_email)
    print("\nA TypedDict is an ordinary dict at run time: no checks happen when you build one.")
    wrong = {"employee_id": "seven", "name": "X", "department": "Y", "salary": 1.0}
    print("  accepted at run time:", type(wrong).__name__, "(mypy would reject a wrong type in a literal annotated as Employee)")
    print("\nvalidate_employee() adds the run-time checks for data you did not write yourself:")
    attempt("valid data", lambda: validate_employee(employee)["name"])
    attempt("employee_id is text", lambda: validate_employee(wrong))
    attempt("missing keys", lambda: validate_employee({"name": "X"}))
    attempt("unknown key", lambda: validate_employee({**employee, "bonus": 1}))
    attempt("salary <= 0", lambda: validate_employee({**employee, "salary": 0}))


# ======================================================================
#  TASK 7 - GENERIC FUNCTION
# ======================================================================
T = TypeVar("T")
D = TypeVar("D")


def first(items: Sequence[T]) -> T:
    """Return the first item. The return type follows the element type: list[int] -> int, list[str] -> str.

    Decision for an empty list: raise IndexError. Returning None would make the return type
    Optional[T] and force every caller to check for None; an exception is clearer for a "must have one" function.
    """
    if not items:
        raise IndexError("first() needs a non-empty sequence")
    return items[0]


def first_or(items: Sequence[T], default: D) -> Union[T, D]:
    """The forgiving version: the caller chooses what an empty sequence returns."""
    return items[0] if items else default


@task(7, "Generic function (TypeVar)")
def task7() -> None:
    numbers = [3, 1, 2]
    words = ["pear", "apple"]
    print("first([3, 1, 2])      ->", first(numbers), "(a type checker infers int)")
    print("first(['pear'...])    ->", first(words), "(a type checker infers str)")
    print("first((1.5, 2.5))     ->", first((1.5, 2.5)), "(any Sequence works, inferred float)")
    print("first('hello')        ->", first("hello"), "(a string is a Sequence[str])")
    attempt("first([])", lambda: first([]))
    print("first_or([], None)    ->", first_or([], None))
    print("first_or([], 'n/a')   ->", first_or([], "n/a"))
    print("first_or([9], 'n/a')  ->", first_or([9], "n/a"))
    print("\nHow the type variable works:  def first(items: Sequence[T]) -> T")
    print("  The same T appears in the parameter and the result, so whatever element type goes in comes out.")
    print("  Check with mypy by adding  reveal_type(first([1, 2]))  to a file; it reports 'builtins.int'.")


# ======================================================================
#  TASK 10 - PARAMETRIZED TESTS WITH PYTEST
# ======================================================================
def is_even(number: int) -> bool:
    """True for even integers (including 0 and negative numbers). Rejects bool, floats and text."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError(f"is_even() needs an int, not {type(number).__name__}")
    return number % 2 == 0


EVEN_CASES = [
    (2, True, "positive-even"), (7, False, "positive-odd"), (100, True, "larger-even"), (101, False, "larger-odd"),
    (-2, True, "negative-even"), (-3, False, "negative-odd"), (0, True, "zero"),
    (10 ** 20, True, "very-large-even"), (-(10 ** 20) - 1, False, "very-large-negative-odd"),
]

if pytest is not None:
    @pytest.mark.parametrize("number, expected", [pytest.param(n, e, id=i) for n, e, i in EVEN_CASES])
    def test_is_even(number, expected):
        assert is_even(number) is expected

    @pytest.mark.parametrize("bad_value", [2.0, "4", None, True, [2]])
    def test_is_even_rejects_non_integers(bad_value):
        with pytest.raises(TypeError):
            is_even(bad_value)


class TestIsEvenWithoutPytest(unittest.TestCase):
    """The same table of cases with plain unittest (subTest), so the check also runs without pytest."""

    def test_table(self):
        for number, expected, label in EVEN_CASES:
            with self.subTest(case=label):
                self.assertIs(is_even(number), expected)

    def test_rejects_non_integers(self):
        for bad_value in (2.0, "4", None, True, [2]):
            with self.subTest(value=bad_value), self.assertRaises(TypeError):
                is_even(bad_value)


@task(10, "Parametrized tests with pytest")
def task10() -> None:
    print("Function: is_even(number). Cases: positive, negative, zero, very large and invalid values.")
    if importlib.util.find_spec("pytest") is None:
        print("  pytest is not installed. Install it with:  python -m pip install pytest")
        print("  Meanwhile, the same cases run with unittest:")
        run_unittests(TestIsEvenWithoutPytest)
        return
    command = [sys.executable, "-m", "pytest", "-v", "--color=no", "-p", "no:cacheprovider", "-k", "test_is_even", str(Path(__file__).resolve())]
    print("  $ python -m pytest -v -k test_is_even practice.py")
    completed = subprocess.run(command, capture_output=True, text=True)
    for line in (completed.stdout + completed.stderr).strip().splitlines()[-40:]:
        print("   ", line)
    print(f"  -> {'all tests passed' if completed.returncode == 0 else 'some tests FAILED'}")


# ======================================================================
#  TASK 11 - TEST FILE HANDLING
# ======================================================================
PathLike = Union[str, Path]


def save_text(path: PathLike, text: str, *, encoding: str = "utf-8") -> int:
    """Write `text` to `path` (replacing any old content; parent folders are created). Returns len(text)."""
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, not {type(text).__name__}")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding=encoding)
    return len(text)


def append_text(path: PathLike, text: str, *, encoding: str = "utf-8") -> int:
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, not {type(text).__name__}")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding=encoding) as handle:
        return handle.write(text)


def read_text_file(path: PathLike, *, encoding: str = "utf-8") -> str:
    """Return the whole file as text. A missing file raises FileNotFoundError (it is not hidden)."""
    return Path(path).read_text(encoding=encoding)


class FileTestCase(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)                 # the folder and everything in it is deleted after each test
        self.folder = Path(temp.name)


class TestSaveAndRead(FileTestCase):
    def test_round_trip(self):
        path = self.folder / "note.txt"
        self.assertEqual(save_text(path, "Hello\nWorld"), 11)
        self.assertEqual(read_text_file(path), "Hello\nWorld")

    def test_overwrites_existing_content(self):
        path = self.folder / "note.txt"
        save_text(path, "old content that is longer")
        save_text(path, "new")
        self.assertEqual(read_text_file(path), "new")

    def test_empty_text(self):
        path = self.folder / "empty.txt"
        self.assertEqual(save_text(path, ""), 0)
        self.assertEqual(read_text_file(path), "")

    def test_utf8_text(self):
        path = self.folder / "unicode.txt"
        text = "café ☕ 日本語"
        save_text(path, text)
        self.assertEqual(read_text_file(path), text)

    def test_accepts_str_paths(self):
        path = str(self.folder / "as_string.txt")
        save_text(path, "ok")
        self.assertEqual(read_text_file(path), "ok")

    def test_creates_missing_parent_folders(self):
        path = self.folder / "a" / "b" / "deep.txt"
        save_text(path, "deep")
        self.assertTrue(path.is_file())

    def test_non_text_is_rejected_and_no_file_is_written(self):
        path = self.folder / "bad.txt"
        with self.assertRaises(TypeError):
            save_text(path, 123)
        self.assertFalse(path.exists())

    def test_append(self):
        path = self.folder / "log.txt"
        save_text(path, "one\n")
        append_text(path, "two\n")
        self.assertEqual(read_text_file(path), "one\ntwo\n")

    def test_append_creates_the_file(self):
        path = self.folder / "new.txt"
        append_text(path, "first")
        self.assertEqual(read_text_file(path), "first")


class TestMissingAndInvalidFiles(FileTestCase):
    def test_missing_file_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            read_text_file(self.folder / "does_not_exist.txt")

    def test_reading_a_folder_raises_an_os_error(self):
        with self.assertRaises(OSError):              # IsADirectoryError on Linux/macOS, PermissionError on Windows
            read_text_file(self.folder)

    def test_wrong_encoding_raises_unicode_error(self):
        path = self.folder / "latin.txt"
        path.write_bytes("café".encode("latin-1"))
        with self.assertRaises(UnicodeDecodeError):
            read_text_file(path)


@task(11, "Test file handling (temporary folders)")
def task11() -> None:
    print("Functions: save_text, append_text, read_text_file. Every test works inside a temporary folder")
    print("that is deleted afterwards, so none of your own files are touched.")
    run_unittests(TestSaveAndRead, TestMissingAndInvalidFiles)


# ======================================================================
#  TASK 12 - TEST A JSON CONVERTER
# ======================================================================
class JsonError(ValueError):
    """The data could not be converted to or from JSON."""


def dict_to_json(data: Mapping[str, Any], *, indent: Optional[int] = None) -> str:
    """Convert a dictionary to JSON text. Raises JsonError for values JSON cannot represent."""
    if not isinstance(data, Mapping):
        raise JsonError(f"Expected a dictionary, got {type(data).__name__}")
    try:
        return json.dumps(data, indent=indent, ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as err:         # e.g. a set, a date, nan, or non-string keys
        raise JsonError(f"Cannot convert to JSON: {err}") from err


def json_to_dict(text: str) -> dict[str, Any]:
    """Parse JSON text that must contain an object. Raises JsonError for anything else."""
    if not isinstance(text, str):
        raise JsonError(f"Expected JSON text, got {type(text).__name__}")
    try:
        result = json.loads(text)
    except json.JSONDecodeError as err:
        raise JsonError(f"Invalid JSON: {err.msg} (line {err.lineno}, column {err.colno})") from err
    if not isinstance(result, dict):
        raise JsonError(f"Expected a JSON object at the top level, got {type(result).__name__}")
    return result


class TestDictToJson(unittest.TestCase):
    def test_simple_dictionary(self):
        self.assertEqual(json.loads(dict_to_json({"name": "Asha", "age": 21})), {"name": "Asha", "age": 21})

    def test_nested_data_and_all_json_types(self):
        data = {"a": [1, 2.5, None, True], "b": {"c": "d"}, "e": []}
        self.assertEqual(json.loads(dict_to_json(data)), data)

    def test_empty_dictionary(self):
        self.assertEqual(dict_to_json({}), "{}")

    def test_unicode_is_kept_readable(self):
        self.assertIn("café", dict_to_json({"word": "café"}))

    def test_indent(self):
        self.assertIn("\n  ", dict_to_json({"a": 1}, indent=2))

    def test_set_is_rejected(self):
        with self.assertRaises(JsonError):
            dict_to_json({"tags": {"a", "b"}})

    def test_custom_object_is_rejected(self):
        with self.assertRaises(JsonError):
            dict_to_json({"obj": object()})

    def test_nan_is_rejected(self):
        with self.assertRaises(JsonError):
            dict_to_json({"x": float("nan")})

    def test_non_dictionary_is_rejected(self):
        with self.assertRaises(JsonError):
            dict_to_json([1, 2, 3])


class TestJsonToDict(unittest.TestCase):
    def test_valid_object(self):
        self.assertEqual(json_to_dict('{"a": 1, "b": [true, null]}'), {"a": 1, "b": [True, None]})

    def test_round_trip(self):
        data = {"id": 7, "name": "Café", "scores": [1.5, 2], "extra": None}
        self.assertEqual(json_to_dict(dict_to_json(data)), data)

    def test_whitespace_around_the_text_is_fine(self):
        self.assertEqual(json_to_dict('  \n{"a": 1}\n '), {"a": 1})

    def test_invalid_json_inputs(self):
        for bad in ("", "not json", "{'a': 1}", '{"a": 1,}', '{"a": 1', '{"a": }', '{"a" 1}'):
            with self.subTest(text=bad), self.assertRaises(JsonError):
                json_to_dict(bad)

    def test_error_message_gives_the_position(self):
        with self.assertRaisesRegex(JsonError, r"line 1, column"):
            json_to_dict('{"a": 1,}')

    def test_top_level_must_be_an_object(self):
        for text in ("[1, 2]", "42", '"text"', "null", "true"):
            with self.subTest(text=text), self.assertRaises(JsonError):
                json_to_dict(text)

    def test_non_text_input(self):
        with self.assertRaises(JsonError):
            json_to_dict(None)

    def test_original_decoder_error_is_kept_as_the_cause(self):
        try:
            json_to_dict("{")
        except JsonError as err:
            self.assertIsInstance(err.__cause__, json.JSONDecodeError)


@task(12, "Test a JSON converter")
def task12() -> None:
    print("Functions: dict_to_json and json_to_dict. Tests cover valid data and invalid JSON input.")
    attempt("json_to_dict('{\"a\": 1}')", lambda: json_to_dict('{"a": 1}'))
    attempt("json_to_dict('{\"a\": 1,}')", lambda: json_to_dict('{"a": 1,}'))
    attempt("dict_to_json({'tags': {1, 2}})", lambda: dict_to_json({"tags": {1, 2}}))
    print()
    run_unittests(TestDictToJson, TestJsonToDict)


# ======================================================================
#  TASK 13 - FROZEN DATACLASS
# ======================================================================
@dataclass(frozen=True)
class Coordinate:
    latitude: float
    longitude: float

    def __post_init__(self) -> None:
        if not -90 <= self.latitude <= 90:
            raise ValueError(f"latitude must be between -90 and 90 (got {self.latitude})")
        if not -180 <= self.longitude <= 180:
            raise ValueError(f"longitude must be between -180 and 180 (got {self.longitude})")

    def moved(self, d_lat: float, d_lon: float) -> Coordinate:
        """A frozen object is never edited; build a modified copy instead."""
        return replace(self, latitude=self.latitude + d_lat, longitude=self.longitude + d_lon)


@dataclass(frozen=True)
class Trip:
    name: str
    stops: list[str]                                    # a frozen dataclass can still hold a mutable list


@task(13, "Frozen dataclass")
def task13() -> None:
    home = Coordinate(28.6139, 77.2090)
    print(home)
    try:
        home.latitude = 0.0                             # type: ignore[misc]
    except FrozenInstanceError as err:
        print("  assignment ->", type(err).__name__ + ":", err)
    try:
        del home.longitude                              # type: ignore[misc]
    except FrozenInstanceError as err:
        print("  deletion   ->", type(err).__name__ + ":", err)
    print("  FrozenInstanceError is an AttributeError:", issubclass(FrozenInstanceError, AttributeError))
    print("\nWhat frozen=True gives you:")
    check("equal values are equal objects", home == Coordinate(28.6139, 77.2090))
    check("it is hashable: usable in sets and as dict keys", len({home, Coordinate(28.6139, 77.2090)}) == 1)
    print("  moved() returns a NEW object:", home.moved(0.5, -0.5), "| original unchanged:", home)
    attempt("invalid latitude", lambda: Coordinate(95, 0))

    print("\nWhat it does NOT guarantee:")
    trip = Trip("Weekend", ["Agra"])
    trip.stops.append("Jaipur")
    print("  1. Not deeply immutable: the list inside a frozen object can still change ->", trip)
    try:
        hash(trip)
    except TypeError as err:
        print("  2. Such an object is not hashable either:", err)
    object.__setattr__(home, "latitude", 1.0)
    print("  3. Not tamper-proof: object.__setattr__ bypasses it ->", home)
    print("  4. It protects attribute assignment, not the meaning of your data; validate in __post_init__.")
    print("  5. A type checker also reports assignments to frozen fields before you run the code.")


# ======================================================================
#  TASK 14 - DATACLASS SERIALIZATION
# ======================================================================
@dataclass
class Enrollment:
    student: Student                                    # a nested dataclass
    enrolled_on: date
    fee: Decimal


def json_default(value: object) -> object:
    """Called by json.dumps for values it cannot serialize itself."""
    if isinstance(value, (datetime, date)):
        return value.isoformat()                        # '2026-12-24' - sorts correctly and is easy to parse back
    if isinstance(value, Decimal):
        return str(value)                               # a string keeps the exact digits (a JSON number would become a float)
    if isinstance(value, (set, frozenset)):
        return sorted(value)
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def enrollment_to_json(enrollment: Enrollment, indent: Optional[int] = 2) -> str:
    return json.dumps(asdict(enrollment), default=json_default, indent=indent)


def enrollment_from_json(text: str) -> Enrollment:
    data = json.loads(text)
    return Enrollment(student=Student(**data["student"]),
                      enrolled_on=date.fromisoformat(data["enrolled_on"]),
                      fee=Decimal(data["fee"]))


@task(14, "Dataclass serialization (asdict and JSON)")
def task14() -> None:
    record = Enrollment(Student(101, "Asha Rao", "Physics", [80, 92.5]), date(2026, 12, 24), Decimal("1250.50"))
    as_dictionary = asdict(record)
    print("asdict():", as_dictionary)
    print("  nested dataclass became a dict:", type(as_dictionary["student"]).__name__,
          "| date and Decimal are still Python objects:", type(as_dictionary["enrolled_on"]).__name__, type(as_dictionary["fee"]).__name__)
    attempt("plain json.dumps(asdict(record))", lambda: json.dumps(as_dictionary))
    text = enrollment_to_json(record)
    print("\nWith json_default (date -> ISO text, Decimal -> string):")
    print(text)
    restored = enrollment_from_json(text)
    check("reading it back gives an equal object", restored == record)
    check("the date is a real date again", isinstance(restored.enrolled_on, date))
    check("the money is exact", restored.fee == Decimal("1250.50"))
    attempt("an unsupported type still fails clearly", lambda: json.dumps({"x": object()}, default=json_default))
    print("\nOther options: a custom json.JSONEncoder subclass, or a to_dict() method on the dataclass.")
    print("asdict() copies recursively, so changing the dictionary never changes the original object.")


# ======================================================================
#  TASK 15 - MINI TESTED APPLICATION: INVENTORY MANAGER
# ======================================================================
Inventory = dict[int, Product]          # a type alias: product ID -> Product


class InventoryError(Exception):
    """Base class for inventory problems."""


class DuplicateProductError(InventoryError):
    pass


class ProductNotFoundError(InventoryError):
    pass


def new_inventory() -> Inventory:
    return {}


def add_product(inventory: Inventory, product: Product) -> None:
    if product.product_id in inventory:
        raise DuplicateProductError(f"A product with ID {product.product_id} already exists")
    inventory[product.product_id] = product


def get_product(inventory: Inventory, product_id: int) -> Product:
    try:
        return inventory[product_id]
    except KeyError:
        raise ProductNotFoundError(f"No product with ID {product_id}") from None


def update_quantity(inventory: Inventory, product_id: int, change: int) -> Product:
    """Add or remove stock. Raises InsufficientStockError if the quantity would go below zero."""
    product = get_product(inventory, product_id)
    product.update_stock(change)
    return product


def remove_product(inventory: Inventory, product_id: int) -> Product:
    get_product(inventory, product_id)
    return inventory.pop(product_id)


def find_products(inventory: Inventory, term: str = "", *, category: Optional[str] = None) -> list[Product]:
    """Products whose name contains `term` (case-insensitive), optionally limited to one category."""
    needle = term.strip().lower()
    wanted = category.strip().lower() if category is not None else None
    matches = [p for p in inventory.values()
               if needle in p.name.lower() and (wanted is None or p.category.lower() == wanted)]
    return sorted(matches, key=lambda p: p.product_id)


def total_inventory_value(inventory: Inventory) -> Decimal:
    return sum((product.total_value() for product in inventory.values()), Decimal("0.00"))


def low_stock(inventory: Inventory, threshold: int = 5) -> list[Product]:
    return sorted((p for p in inventory.values() if p.quantity <= threshold), key=lambda p: p.quantity)


def sample_inventory() -> Inventory:
    inventory = new_inventory()
    for product in (Product(1, "Pen", Decimal("10.50"), 40, "Stationery"),
                    Product(2, "Notebook", Decimal("45.00"), 12, "Stationery"),
                    Product(3, "Backpack", Decimal("799.00"), 3, "Bags"),
                    Product(4, "Mouse", Decimal("450.00"), 8, "Electronics")):
        add_product(inventory, product)
    return inventory


def format_products(products: list[Product]) -> str:
    if not products:
        return "(no products)"
    lines = [f"{'ID':>3}  {'Name':<12}{'Category':<12}{'Price':>10}{'Qty':>6}{'Value':>12}"]
    lines += [f"{p.product_id:>3}  {p.name:<12}{p.category:<12}{p.price:>10,.2f}{p.quantity:>6}{p.total_value():>12,.2f}"
              for p in sorted(products, key=lambda p: p.product_id)]
    return "\n".join(lines)


def inventory_menu() -> None:
    inventory = sample_inventory()
    print("Inventory manager (sample data loaded). a=add u=update qty f=find l=list v=total value s=low stock q=back")
    while True:
        choice = input("inventory> ").strip().lower()
        try:
            if choice in ("q", ""):
                break
            if choice == "a":
                product = Product(int(input("  ID: ")), input("  Name: "), Decimal(input("  Price: ")),
                                  int(input("  Quantity: ")), input("  Category: "))
                add_product(inventory, product)
                print("  Added", product.name)
            elif choice == "u":
                product = update_quantity(inventory, int(input("  ID: ")), int(input("  Change (+/-): ")))
                print(f"  {product.name} now has {product.quantity}")
            elif choice == "f":
                print(format_products(find_products(inventory, input("  Name contains: "))))
            elif choice == "l":
                print(format_products(list(inventory.values())))
            elif choice == "v":
                print(f"  Total inventory value: {total_inventory_value(inventory):,.2f}")
            elif choice == "s":
                print(format_products(low_stock(inventory)))
            else:
                print("  Choose a, u, f, l, v, s or q.")
        except (InventoryError, InsufficientStockError, ValueError, TypeError, InvalidOperation) as err:
            print("  Error:", err)


class InventoryTestCase(unittest.TestCase):
    def setUp(self):
        self.inventory = new_inventory()
        add_product(self.inventory, Product(1, "Pen", Decimal("10.50"), 4, "Stationery"))
        add_product(self.inventory, Product(2, "Notebook", Decimal("45.00"), 10, "Stationery"))
        add_product(self.inventory, Product(3, "Mouse", Decimal("450.00"), 2, "Electronics"))


class TestAddingProducts(InventoryTestCase):
    def test_product_is_added(self):
        add_product(self.inventory, Product(4, "Bag", Decimal("799"), 1, "Bags"))
        self.assertEqual(get_product(self.inventory, 4).name, "Bag")
        self.assertEqual(len(self.inventory), 4)

    def test_duplicate_id_is_rejected_and_nothing_changes(self):
        with self.assertRaises(DuplicateProductError):
            add_product(self.inventory, Product(1, "Other", Decimal("1.00"), 1, "X"))
        self.assertEqual(get_product(self.inventory, 1).name, "Pen")

    def test_unknown_id(self):
        with self.assertRaises(ProductNotFoundError):
            get_product(self.inventory, 99)


class TestUpdatingQuantities(InventoryTestCase):
    def test_increase(self):
        self.assertEqual(update_quantity(self.inventory, 1, 6).quantity, 10)

    def test_decrease(self):
        self.assertEqual(update_quantity(self.inventory, 1, -3).quantity, 1)

    def test_remove_everything(self):
        self.assertEqual(update_quantity(self.inventory, 1, -4).quantity, 0)

    def test_cannot_go_below_zero_and_stock_is_unchanged(self):
        with self.assertRaises(InsufficientStockError):
            update_quantity(self.inventory, 1, -5)
        self.assertEqual(get_product(self.inventory, 1).quantity, 4)

    def test_unknown_product(self):
        with self.assertRaises(ProductNotFoundError):
            update_quantity(self.inventory, 42, 1)

    def test_change_must_be_an_int(self):
        with self.assertRaises(TypeError):
            update_quantity(self.inventory, 1, 1.5)


class TestFindingProducts(InventoryTestCase):
    def test_name_search_is_case_insensitive_and_partial(self):
        self.assertEqual([p.name for p in find_products(self.inventory, "NOTE")], ["Notebook"])

    def test_empty_term_returns_everything_sorted_by_id(self):
        self.assertEqual([p.product_id for p in find_products(self.inventory)], [1, 2, 3])

    def test_category_filter(self):
        names = [p.name for p in find_products(self.inventory, category="stationery")]
        self.assertEqual(names, ["Pen", "Notebook"])

    def test_no_match_gives_an_empty_list(self):
        self.assertEqual(find_products(self.inventory, "laptop"), [])


class TestTotalValue(InventoryTestCase):
    def test_total_is_exact(self):
        # 4 x 10.50 + 10 x 45.00 + 2 x 450.00 = 42.00 + 450.00 + 900.00
        self.assertEqual(total_inventory_value(self.inventory), Decimal("1392.00"))

    def test_empty_inventory(self):
        self.assertEqual(total_inventory_value(new_inventory()), Decimal("0.00"))

    def test_total_changes_after_a_stock_update(self):
        update_quantity(self.inventory, 3, 1)
        self.assertEqual(total_inventory_value(self.inventory), Decimal("1842.00"))

    def test_result_is_a_decimal(self):
        self.assertIsInstance(total_inventory_value(self.inventory), Decimal)


class TestOtherOperations(InventoryTestCase):
    def test_low_stock(self):
        self.assertEqual([p.name for p in low_stock(self.inventory, 4)], ["Mouse", "Pen"])

    def test_remove_product(self):
        removed = remove_product(self.inventory, 2)
        self.assertEqual(removed.name, "Notebook")
        self.assertNotIn(2, self.inventory)

    def test_remove_unknown_product(self):
        with self.assertRaises(ProductNotFoundError):
            remove_product(self.inventory, 77)


class TestProductValidation(unittest.TestCase):
    def test_float_price_is_rejected(self):
        with self.assertRaises(TypeError):
            Product(1, "X", 9.99, 1, "C")

    def test_zero_or_negative_price(self):
        for price in (Decimal("0"), Decimal("-1.00")):
            with self.subTest(price=price), self.assertRaises(ValueError):
                Product(1, "X", price, 1, "C")

    def test_too_many_decimal_places(self):
        with self.assertRaises(ValueError):
            Product(1, "X", Decimal("1.999"), 1, "C")

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            Product(1, "X", Decimal("1.00"), -1, "C")

    def test_bad_ids_and_names(self):
        with self.assertRaises(ValueError):
            Product(0, "X", Decimal("1.00"), 1, "C")
        with self.assertRaises(ValueError):
            Product(1, "  ", Decimal("1.00"), 1, "C")
        with self.assertRaises(TypeError):
            Product("1", "X", Decimal("1.00"), 1, "C")

    def test_integer_price_is_converted_to_decimal(self):
        self.assertEqual(Product(1, "X", 5, 1, "C").price, Decimal("5"))


INVENTORY_TESTS = (TestAddingProducts, TestUpdatingQuantities, TestFindingProducts, TestTotalValue,
                   TestOtherOperations, TestProductValidation)


@task(15, "Mini tested application (inventory manager)")
def task15() -> None:
    inventory = sample_inventory()
    print(format_products(list(inventory.values())))
    print("\nBusiness operations (plain functions):")
    attempt("add_product (new ID)", lambda: add_product(inventory, Product(5, "Eraser", Decimal("5.00"), 100, "Stationery")))
    attempt("add_product (duplicate ID)", lambda: add_product(inventory, Product(5, "Other", Decimal("1.00"), 1, "X")))
    attempt("update_quantity(1, -10)", lambda: update_quantity(inventory, 1, -10).quantity)
    attempt("update_quantity(1, -500)", lambda: update_quantity(inventory, 1, -500))
    attempt("find_products('book')", lambda: [p.name for p in find_products(inventory, "book")])
    attempt("find_products(category='stationery')", lambda: [p.name for p in find_products(inventory, category="stationery")])
    attempt("total_inventory_value", lambda: total_inventory_value(inventory))
    attempt("low_stock(5)", lambda: [p.name for p in low_stock(inventory)])
    print("\nTests:")
    run_unittests(*INVENTORY_TESTS)
    if input("\nOpen the interactive inventory menu? (y/N): ").strip().lower() == "y":
        inventory_menu()


# ======================================================================
#  MENU
# ======================================================================
ALL_UNITTEST_CLASSES = (CALCULATOR_TESTS + STUDENT_TESTS + (TestIsEvenWithoutPytest, TestSaveAndRead, TestMissingAndInvalidFiles,
                        TestDictToJson, TestJsonToDict) + INVENTORY_TESTS)


def run_all_tests() -> None:
    print("All unittest tests in this file:")
    run_unittests(*ALL_UNITTEST_CLASSES)
    if pytest is None:
        print("(pytest is not installed; Task 10 ran its unittest version. Install with: python -m pip install pytest)")


def show_menu() -> None:
    print("\n" + "=" * 56)
    print("      Day 29 - Type Hints, Dataclasses and Testing")
    print("=" * 56)
    for number, (title, _) in sorted(TASKS.items()):
        print(f"  {number:>2}. {title}")
    print("   t. run ALL tests")


def main() -> None:
    show_menu()
    while True:
        choice = input("\nTask number (m = menu, t = all tests, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            return
        if choice == "m":
            show_menu()
        elif choice == "t":
            run_all_tests()
        elif choice.isdigit() and int(choice) in TASKS:
            number = int(choice)
            print(f"\n--- Task {number}: {TASKS[number][0]} ---")
            try:
                TASKS[number][1]()
            except (KeyboardInterrupt, EOFError):
                print("\n(Task cancelled.)")
        else:
            print("Please enter a number from 1 to 15.")


if __name__ == "__main__":
    main()