# Day 29 — Type Hints, Dataclasses and Testing

## 1. Introduction

As Python programs grow, keeping code understandable and reliable becomes more important. Three useful tools help achieve this:

- **Type hints** describe the kinds of values a variable, parameter, or function is expected to use.
- **Dataclasses** reduce repetitive code when creating classes mainly intended to store structured data.
- **Testing** checks whether program behavior matches its requirements and helps prevent regressions when code changes.

These features do not replace good program design. They make intentions clearer, reduce avoidable mistakes, and make code easier to maintain.

---

# Part A — Type Hints

## 2. What Are Type Hints?

A type hint is an annotation that communicates the expected type of a value.

Python is dynamically typed: a variable can refer to objects of different types during its lifetime.

```python
value = 10
value = "Python"
```

Type hints allow you to document the expected types without changing Python into a statically typed language.

```python
age: int = 21
name: str = "Aarav"
price: float = 99.50
is_active: bool = True
```

Python generally does not enforce these annotations at runtime.

```python
age: int = "twenty"  # Python normally allows this assignment
```

A static type checker or a capable editor can identify the mismatch.

### Why use type hints?

- Make function inputs and outputs easier to understand.
- Improve editor autocomplete and navigation.
- Help static type-checking tools detect likely errors.
- Make collaboration and maintenance easier.
- Clarify the expected structure of complex data.

Type hints are especially useful in functions, classes, APIs, and larger projects.

## 3. Annotating Variables and Functions

### 3.1 Variable annotations

```python
name: str = "Riya"
age: int = 22
marks: list[float] = [82.5, 91.0, 76.5]
```

An annotation can also be written without assigning a value immediately:

```python
result: int
result = 100
```

A variable annotation does not automatically create a value.

### 3.2 Function parameter and return annotations

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

- `price: float` describes the expected parameter type.
- `quantity: int` describes the expected parameter type.
- `-> float` describes the expected return type.

A function that intentionally returns no meaningful value can use `None`:

```python
def display_message(message: str) -> None:
    print(message)
```

A function may also accept and return more complex types:

```python
def get_names() -> list[str]:
    return ["Asha", "Rohan", "Meera"]
```

### 3.3 Type hints do not perform conversion

```python
def add_numbers(a: int, b: int) -> int:
    return a + b

add_numbers("10", "20")  # Runtime behavior is string concatenation
```

The annotations do not convert strings to integers. Validate or convert input explicitly when needed.

## 4. Built-in Collection Type Hints

In modern Python, built-in collection types can be parameterized directly.

```python
names: list[str] = ["Asha", "Rohan"]
scores: tuple[int, ...] = (80, 90, 85)
unique_ids: set[int] = {101, 102, 103}
student: dict[str, int] = {"Asha": 90, "Rohan": 85}
```

The type inside square brackets describes the collection's contents.

### 4.1 Lists

```python
def calculate_average(marks: list[float]) -> float:
    return sum(marks) / len(marks)
```

This describes a list containing floating-point values. It does not automatically validate every item at runtime.

### 4.2 Tuples

A tuple with fixed element types and positions:

```python
student_record: tuple[str, int, float] = ("Asha", 21, 89.5)
```

A tuple containing any number of values of one type:

```python
coordinates: tuple[float, ...] = (10.5, 20.5, 30.5)
```

### 4.3 Dictionaries

```python
prices: dict[str, float] = {
    "Notebook": 45.0,
    "Pen": 10.0
}
```

Here, keys are strings and values are floats.

### 4.4 Nested collections

```python
marks: dict[str, list[int]] = {
    "Asha": [80, 90, 85],
    "Rohan": [75, 88, 92]
}
```

Read nested annotations from the outside inward:

- Dictionary key: `str`
- Dictionary value: `list[int]`

## 5. Union Types

Sometimes a value can have more than one valid type. A union represents alternatives.

Python 3.10 and later support the `|` operator:

```python
user_id: int | str
```

This means the value may be an integer or a string.

```python
def find_user(user_id: int | str) -> str:
    return f"Searching for user: {user_id}"
```

The older `typing.Union` syntax is also available:

```python
from typing import Union

user_id: Union[int, str]
```

Prefer `int | str` in modern Python when the project's supported version is 3.10 or later.

### 5.1 Optional values

A value that may be a particular type or `None` can be annotated with a union:

```python
middle_name: str | None = None
```

The equivalent older form is:

```python
from typing import Optional

middle_name: Optional[str] = None
```

`Optional[str]` means `str | None`; it does not mean that the argument can simply be omitted. Whether an argument is optional to provide is determined by its default value.

```python
def greet(name: str, title: str | None = None) -> str:
    if title is None:
        return f"Hello, {name}"
    return f"Hello, {title} {name}"
```

## 6. Type Aliases

A type alias gives a descriptive name to a type expression.

```python
StudentMarks = dict[str, list[float]]

records: StudentMarks = {
    "Asha": [80.0, 90.0],
    "Rohan": [75.0, 88.0]
}
```

Aliases can make complicated annotations easier to read.

For an explicit alias in modern Python:

```python
type UserId = int | str
```

The `type` statement for aliases was introduced in Python 3.12. For projects supporting older versions, a conventional assignment is widely used:

```python
UserId = int | str
```

## 7. The `Any` Type

`Any` represents a value whose type is not restricted by the type checker.

```python
from typing import Any

def display_value(value: Any) -> None:
    print(value)
```

Use `Any` when the type is genuinely unknown or dynamic. Avoid using it everywhere: excessive `Any` removes many benefits of static type checking.

`object` is different. Every Python value is compatible with `object`, but a type checker does not allow arbitrary operations on an `object` until its type is narrowed.

```python
def display(value: object) -> None:
    print(value)
```

## 8. Type Narrowing and `isinstance()`

When a value has a union type, check which type it currently has before using type-specific operations.

```python
def normalize_id(value: int | str) -> str:
    if isinstance(value, int):
        return str(value)

    return value.strip()
```

Inside the first branch, the type checker can treat `value` as an integer. In the second branch, it can treat it as a string.

This process is called **type narrowing**.

Other checks that can help narrow types include:

- `isinstance()`
- `is None`
- `isinstance(value, SomeClass)`
- checking a `Literal` value or a tagged field in structured data

Do not rely on annotations alone to validate untrusted input. Use runtime validation at application boundaries.

## 9. The `typing` Module

The `typing` module provides tools for describing more advanced types.

### 9.1 `Callable`

Use `Callable` to describe a function or other callable object.

```python
from collections.abc import Callable

def apply_operation(
    a: int,
    b: int,
    operation: Callable[[int, int], int]
) -> int:
    return operation(a, b)

def add(a: int, b: int) -> int:
    return a + b

result = apply_operation(10, 5, add)
```

`Callable[[int, int], int]` means a callable accepting two integers and returning an integer.

For modern Python, collection-style interfaces such as `Callable`, `Iterable`, and `Sequence` are commonly imported from `collections.abc`.

### 9.2 `Literal`

`Literal` restricts a value to a specific set of allowed values.

```python
from typing import Literal

Status = Literal["pending", "approved", "rejected"]

def update_status(status: Status) -> None:
    print(status)
```

A type checker can flag values outside the declared alternatives.

### 9.3 `TypedDict`

`TypedDict` describes dictionaries with a known set of keys and value types.

```python
from typing import TypedDict

class Student(TypedDict):
    name: str
    age: int
    marks: float

student: Student = {
    "name": "Asha",
    "age": 21,
    "marks": 91.5
}
```

A `TypedDict` is useful when working with dictionary-shaped records, such as decoded JSON objects.

It is a typing description, not a runtime validation system. Validate external JSON data before trusting its shape.

### 9.4 `Protocol`

A protocol describes behavior that an object must provide. It supports structural typing: a class can satisfy a protocol by implementing the required members, even without explicitly inheriting from it.

```python
from typing import Protocol

class Printable(Protocol):
    def display(self) -> str:
        ...

class Student:
    def display(self) -> str:
        return "Student details"

def print_item(item: Printable) -> None:
    print(item.display())
```

`Student` satisfies the protocol because it provides a compatible `display()` method.

Protocols are useful when functions should work with different classes that share behavior.

### 9.5 `TypeVar` and generics

A type variable represents a type that is determined by the values passed to a generic function or class.

```python
from typing import TypeVar

T = TypeVar("T")

def get_first(items: list[T]) -> T:
    return items[0]
```

The function preserves the element type:

```python
number = get_first([10, 20, 30])       # inferred as int
name = get_first(["A", "B", "C"])     # inferred as str
```

A generic function is reusable while retaining useful type information.

Modern Python also supports type parameter syntax in Python 3.12:

```python
def get_first[T](items: list[T]) -> T:
    return items[0]
```

Use the syntax supported by the Python versions targeted by your project.

### 9.6 `TypeVar` constraints and bounds

A constrained type variable can be limited to a set of types:

```python
from typing import TypeVar

Number = TypeVar("Number", int, float)

def double(value: Number) -> Number:
    return value * 2
```

A bounded type variable can require a type to be a subtype of a specified base type. This is useful when a generic function needs particular methods or behavior.

## 10. Static Type Checking

Python does not automatically check all type hints when a program runs. Static type checkers inspect code and report likely inconsistencies.

Common tools include:

- **mypy** — a widely used static type checker.
- **Pyright** — a static type checker with strong editor integration.
- **Pylance** — a VS Code language-support extension that uses Pyright technology.

Example:

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity

total = calculate_total("100", 2)
```

A type checker can report that a string was supplied where a float was expected.

Typical workflow using mypy:

```bash
python -m pip install mypy
mypy your_file.py
```

Type checking is separate from running the program. A type checker reports potential issues; it does not automatically repair them.

### Type hints best practices

1. Annotate public functions and important data structures.
2. Use clear, specific types instead of `Any` where possible.
3. Use `None` explicitly when a value may be absent.
4. Keep annotations consistent with actual behavior.
5. Use type narrowing before performing type-specific operations.
6. Validate data received from files, APIs, users, and databases at runtime.
7. Avoid making annotations unnecessarily complicated.
8. Run a type checker regularly in larger projects.

---

# Part B — Dataclasses

## 11. What Is a Dataclass?

A dataclass is a class designed primarily to store data. The `dataclasses` module can automatically generate common methods such as:

- `__init__()` — initializes an object.
- `__repr__()` — provides a useful representation.
- `__eq__()` — compares objects for equality.

Without a dataclass, a simple data class may require repetitive code:

```python
class Student:
    def __init__(self, name: str, age: int, marks: float):
        self.name = name
        self.age = age
        self.marks = marks
```

With a dataclass:

```python
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int
    marks: float
```

Create objects normally:

```python
student1 = Student("Asha", 21, 91.5)
student2 = Student("Rohan", 22, 85.0)

print(student1)
print(student1.name)
print(student1 == student2)
```

The dataclass decorator generates the standard methods based on the declared fields.

## 12. Declaring Dataclass Fields

Fields are declared using annotations.

```python
from dataclasses import dataclass

@dataclass
class Product:
    product_id: int
    name: str
    price: float
    in_stock: bool
```

Fields without default values must normally appear before fields with default values.

Valid:

```python
@dataclass
class User:
    username: str
    active: bool = True
```

Invalid field ordering:

```python
# This raises a TypeError when the dataclass is created.
@dataclass
class InvalidUser:
    active: bool = True
    username: str
```

The rule follows the ordering requirements of generated function parameters.

## 13. Default Values and `default_factory`

A field can have a default value:

```python
@dataclass
class Employee:
    name: str
    department: str = "General"
```

For mutable defaults such as lists and dictionaries, use `field(default_factory=...)`.

```python
from dataclasses import dataclass, field

@dataclass
class ShoppingCart:
    items: list[str] = field(default_factory=list)
```

Each object receives its own list:

```python
cart1 = ShoppingCart()
cart2 = ShoppingCart()

cart1.items.append("Keyboard")

print(cart1.items)  # ['Keyboard']
print(cart2.items)  # []
```

Do not use a shared mutable default:

```python
# Incorrect pattern:
# items: list[str] = []
```

### `field()` options

The `field()` function supports options including:

- `default` — a fixed default value.
- `default_factory` — a callable that creates a value when an object is initialized.
- `init` — whether the field appears in the generated initializer.
- `repr` — whether the field appears in the generated representation.
- `compare` — whether the field participates in generated comparisons.
- `hash` — controls participation in generated hashing behavior.
- `metadata` — optional metadata for external tools or frameworks.

Example:

```python
from dataclasses import dataclass, field

@dataclass
class Account:
    username: str
    password_hash: str = field(repr=False)
    login_count: int = field(default=0, init=False)
```

`password_hash` is excluded from the generated representation. `login_count` is not accepted as an initializer argument.

## 14. Dataclass Configuration Options

The `@dataclass` decorator supports several configuration arguments.

```python
@dataclass(
    init=True,
    repr=True,
    eq=True,
    order=False,
    frozen=False
)
class Product:
    name: str
    price: float
```

Important options:

| Option | Purpose |
|---|---|
| `init=True` | Generate an initializer |
| `repr=True` | Generate a useful representation |
| `eq=True` | Generate equality comparison |
| `order=True` | Generate ordering comparisons |
| `frozen=True` | Prevent normal field reassignment |
| `slots=True` | Generate slots for declared fields |
| `kw_only=True` | Make fields keyword-only in the generated initializer |

### 14.1 Equality

By default, dataclasses generate equality comparison based on comparable fields.

```python
@dataclass
class Point:
    x: int
    y: int

point1 = Point(2, 3)
point2 = Point(2, 3)

print(point1 == point2)  # True
```

### 14.2 Ordering

Set `order=True` to generate ordering methods based on field order.

```python
@dataclass(order=True)
class Product:
    price: float
    name: str

products = [
    Product(100.0, "Pen"),
    Product(50.0, "Notebook")
]

print(sorted(products))
```

Fields are compared in their declared order. Choose the field order carefully.

### 14.3 Frozen dataclasses

A frozen dataclass prevents normal reassignment of its fields after initialization.

```python
@dataclass(frozen=True)
class Coordinate:
    x: float
    y: float

point = Coordinate(10.0, 20.0)
# point.x = 15.0  # Raises FrozenInstanceError
```

A frozen dataclass is not automatically deeply immutable. If a field refers to a mutable object, that object's contents may still be modified.

### 14.4 Slots

`slots=True` creates slots for declared fields and can reduce per-instance memory usage in suitable cases.

```python
@dataclass(slots=True)
class Sensor:
    sensor_id: int
    temperature: float
```

With slots, arbitrary new instance attributes are normally not allowed. Consider inheritance and compatibility requirements before enabling slots.

## 15. `__post_init__()` — Post-Initialization Processing

A dataclass can define `__post_init__()` to perform additional work after the generated initializer has assigned fields.

```python
from dataclasses import dataclass

@dataclass
class Rectangle:
    width: float
    height: float
    area: float = 0.0

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Dimensions must be positive")

        self.area = self.width * self.height
```

Example:

```python
rectangle = Rectangle(10, 5)
print(rectangle.area)  # 50
```

This is useful for validation, calculated fields, and normalizing values.

For fields that should not be supplied by the caller, combine `field(init=False)` with `__post_init__()`:

```python
from dataclasses import dataclass, field

@dataclass
class Circle:
    radius: float
    area: float = field(init=False)

    def __post_init__(self) -> None:
        if self.radius <= 0:
            raise ValueError("Radius must be positive")

        self.area = 3.14159 * self.radius ** 2
```

## 16. Useful Dataclass Functions

The `dataclasses` module provides helper functions.

### 16.1 `asdict()`

Converts a dataclass instance into a dictionary. Nested dataclasses are also converted.

```python
from dataclasses import asdict

student_data = asdict(student1)
print(student_data)
```

### 16.2 `astuple()`

Converts a dataclass instance into a tuple.

```python
from dataclasses import astuple

student_values = astuple(student1)
print(student_values)
```

### 16.3 `replace()`

Creates a new dataclass instance with selected fields changed.

```python
from dataclasses import replace

updated_student = replace(student1, marks=95.0)
```

The original instance is not modified by `replace()`.

### 16.4 `fields()`

Returns information about the dataclass's declared fields.

```python
from dataclasses import fields

for item in fields(Student):
    print(item.name, item.type, item.default)
```

### 16.5 `is_dataclass()`

Checks whether an object or class is a dataclass.

```python
from dataclasses import is_dataclass

print(is_dataclass(Student))   # True
print(is_dataclass(student1))  # True
```

## 17. Dataclasses vs Regular Classes

| Requirement | Dataclass | Regular class |
|---|---|---|
| Store structured data | Very suitable | Suitable |
| Automatic initializer | Yes, by default | Must be written or inherited |
| Automatic representation | Yes, by default | Must be written or inherited |
| Automatic equality | Yes, by default | Usually identity-based unless customized |
| Complex business behavior | Can support it | Often gives more explicit control |
| Custom initialization logic | Supported, with options | Fully manual control |

Use a dataclass when the class mainly represents a record of related values. Use a regular class when the initialization or object behavior requires more specialized control. Dataclasses can still contain methods and validation logic.

## 18. Practical Dataclass Example — Expense Record

```python
from dataclasses import dataclass, field
from datetime import date

@dataclass
class Expense:
    title: str
    amount: float
    category: str
    expense_date: date
    tags: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("Title cannot be empty")

        if self.amount <= 0:
            raise ValueError("Amount must be positive")

    def display(self) -> str:
        return (
            f"{self.title}: {self.amount:.2f} "
            f"({self.category}) on {self.expense_date}"
        )

expense = Expense(
    title="Internet Bill",
    amount=799.0,
    category="Utilities",
    expense_date=date.today(),
    tags=["monthly", "online"]
)

print(expense.display())
```

This example combines typed fields, a safe mutable default, validation, and a regular instance method.

---

# Part C — Testing

## 19. What Is Software Testing?

Software testing is the process of checking whether a program behaves as expected.

A program may run without crashing and still produce incorrect results. Testing helps identify such problems.

For example, consider:

```python
def calculate_discount(price: float, percentage: float) -> float:
    return price * percentage / 100
```

The function runs, but its name suggests it might calculate a discount amount rather than the final price. Tests should verify the intended behavior, not merely that the function executes.

### Benefits of testing

- Detect defects early.
- Verify expected behavior.
- Protect working features when code changes.
- Make refactoring safer.
- Document how functions are expected to behave.
- Improve confidence in a program.

## 20. Common Types of Tests

### 20.1 Unit testing

Tests a small unit of code, such as an individual function or method.

Example: test whether a function correctly adds two numbers.

### 20.2 Integration testing

Tests whether multiple components work correctly together.

Example: test whether a service correctly reads a record from a database and processes it.

### 20.3 System testing

Tests the complete application as a whole.

Example: test the main workflow of a complete student management application.

### 20.4 Regression testing

Checks that previously working behavior still works after code changes.

A test suite that is run after modifications helps catch regressions.

### 20.5 Manual and automated testing

- Manual testing is performed by a person interacting with the application.
- Automated testing uses code to execute checks and report results.

Both approaches can be useful. Automated tests are especially valuable for repeated checks.

## 21. Assertions

An assertion checks whether a condition is true.

```python
assert 10 > 5
```

If the condition is false, Python raises `AssertionError`.

```python
assert 10 < 5, "The condition should be true"
```

Assertions are useful for debugging and checking internal assumptions.

**Important:** Do not use `assert` for essential application validation, security checks, or user input validation. Python can disable assertions when optimization is enabled. Use explicit conditions and exceptions for required runtime checks.

## 22. Testing with `unittest`

`unittest` is part of Python's standard library. It provides a testing framework based on test cases.

### 22.1 A simple function to test

Create a file named `calculator.py`:

```python
def add(a: int, b: int) -> int:
    return a + b

def subtract(a: int, b: int) -> int:
    return a - b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b
```

### 22.2 Writing a test file

Create `test_calculator.py`:

```python
import unittest

from calculator import add, subtract, divide


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 5), 15)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
```

### 22.3 Understanding the structure

- Import `unittest`.
- Import the functions being tested.
- Create a class that inherits from `unittest.TestCase`.
- Write test methods whose names begin with `test_`.
- Use assertion methods to compare actual and expected behavior.
- Use `unittest.main()` to run the tests when the file is executed directly.

### 22.4 Important `unittest` assertion methods

| Method | Purpose |
|---|---|
| `assertEqual(a, b)` | Checks whether two values are equal |
| `assertNotEqual(a, b)` | Checks whether two values are different |
| `assertTrue(x)` | Checks whether a condition is true |
| `assertFalse(x)` | Checks whether a condition is false |
| `assertIs(a, b)` | Checks whether two references are the same object |
| `assertIsNone(x)` | Checks whether a value is `None` |
| `assertIn(a, b)` | Checks whether a value is present in a container |
| `assertNotIn(a, b)` | Checks whether a value is absent from a container |
| `assertRaises(E)` | Checks whether an expected exception is raised |
| `assertAlmostEqual(a, b)` | Compares numeric values approximately |
| `assertGreater(a, b)` | Checks whether `a` is greater than `b` |
| `assertLess(a, b)` | Checks whether `a` is less than `b` |

For floating-point calculations, `assertAlmostEqual()` is often more appropriate than exact equality.

### 22.5 Setup and teardown

`setUp()` runs before each test method. `tearDown()` runs after each test method.

```python
import unittest

class TestExample(unittest.TestCase):

    def setUp(self):
        self.numbers = [10, 20, 30]

    def test_length(self):
        self.assertEqual(len(self.numbers), 3)

    def test_first_value(self):
        self.assertEqual(self.numbers[0], 10)
```

Use setup methods when several tests need similar initial state. Keep tests independent so that one test does not depend on another test's execution order.

### 22.6 Running unittest tests

Run a test file directly:

```bash
python test_calculator.py
```

Use test discovery from the project directory:

```bash
python -m unittest
```

To request verbose output:

```bash
python -m unittest -v
```

By default, discovery looks for test files matching `test*.py`.

## 23. Testing with `pytest`

`pytest` is a popular third-party testing framework. It supports simple test functions and offers additional features.

Install it:

```bash
python -m pip install pytest
```

A basic test:

```python
from calculator import add

def test_add():
    assert add(10, 5) == 15
```

Unlike `unittest`, a basic pytest test does not need to be inside a class.

Run tests:

```bash
pytest
```

Run with more detailed output:

```bash
pytest -v
```

Run one file:

```bash
pytest test_calculator.py
```

Run a specific test by its node ID:

```bash
pytest test_calculator.py::test_add
```

### 23.1 Why does pytest use plain `assert`?

Pytest rewrites assertions to provide detailed failure information.

```python
def test_total():
    actual = 100
    expected = 120

    assert actual == expected
```

If the test fails, pytest displays the compared values.

### 23.2 Testing exceptions with pytest

```python
import pytest

from calculator import divide

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
```

### 23.3 Parametrized tests

Use `pytest.mark.parametrize` to run the same test with multiple input/output combinations.

```python
import pytest

from calculator import add

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (10, 5, 15),
        (-2, 2, 0),
        (0, 0, 0)
    ]
)
def test_add(a, b, expected):
    assert add(a, b) == expected
```

This reduces repeated test code and makes it easy to cover multiple cases.

### 23.4 Fixtures — an introduction

A pytest fixture provides reusable setup or data for tests.

```python
import pytest

@pytest.fixture
def sample_numbers():
    return [10, 20, 30]

def test_total(sample_numbers):
    assert sum(sample_numbers) == 60
```

Pytest supplies the fixture to a test by matching the fixture name to a test function parameter.

## 24. What Should You Test?

For a function, consider these categories:

1. **Normal cases:** Typical valid inputs.
2. **Boundary cases:** Minimum, maximum, empty, or one-item inputs.
3. **Invalid cases:** Incorrect types, missing values, or unsupported inputs.
4. **Edge cases:** Zero, negative values, duplicates, very large values, or unusual combinations.
5. **Exception cases:** Confirm that invalid operations raise the intended exceptions.

Example for an average function:

```python
def calculate_average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("At least one number is required")

    return sum(numbers) / len(numbers)
```

Possible tests:

- A list of positive numbers.
- A list containing negative values.
- A one-element list.
- A list containing zero.
- An empty list.
- A list containing decimal values.

Good tests verify both expected results and expected failures.

## 25. Test Organization and Naming

A small project may use this structure:

```text
project/
│
├── calculator.py
├── student.py
│
└── tests/
    ├── test_calculator.py
    └── test_student.py
```

Good practices:

- Keep tests separate from application code when the project grows.
- Use descriptive names such as `test_divide_by_zero`.
- Keep each test focused on one behavior.
- Avoid depending on test execution order.
- Use predictable test data.
- Test public behavior rather than unnecessary internal implementation details.
- Make tests repeatable; they should not depend on unrelated external state.
- Include tests for errors and boundary conditions.
- Run the complete test suite after meaningful changes.

## 26. Mocking — Basic Idea

Sometimes a function depends on an external service, such as an API, email system, or database. A unit test should not always need to contact the real service.

Mocking replaces a dependency with a controlled substitute.

The standard library provides `unittest.mock`.

```python
from unittest.mock import Mock

send_email = Mock(return_value=True)

result = send_email("user@example.com", "Welcome")

assert result is True
send_email.assert_called_once_with(
    "user@example.com",
    "Welcome"
)
```

A mock can help test whether a dependency was called with expected arguments and control what it returns.

Do not mock every function. Mock external or difficult-to-control dependencies when doing so makes a test more reliable and focused.

---

# Part D — Combining the Concepts

## 27. Mini Example — Typed Student Record Manager

This example combines type hints, a dataclass, validation, and unit testing.

### `student.py`

```python
from dataclasses import dataclass, field, asdict


@dataclass
class Student:
    student_id: int
    name: str
    marks: list[float] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.student_id <= 0:
            raise ValueError("Student ID must be positive")

        if not self.name.strip():
            raise ValueError("Name cannot be empty")

        if any(mark < 0 or mark > 100 for mark in self.marks):
            raise ValueError("Marks must be between 0 and 100")

    def average(self) -> float:
        if not self.marks:
            return 0.0

        return sum(self.marks) / len(self.marks)

    def result(self) -> str:
        return "Pass" if self.average() >= 40 else "Fail"

    def to_dict(self) -> dict[str, object]:
        return asdict(self)
```

### `test_student.py` using unittest

```python
import unittest

from student import Student


class TestStudent(unittest.TestCase):

    def setUp(self):
        self.student = Student(
            student_id=1,
            name="Asha",
            marks=[80, 90, 70]
        )

    def test_average(self):
        self.assertAlmostEqual(self.student.average(), 80)

    def test_result(self):
        self.assertEqual(self.student.result(), "Pass")

    def test_empty_marks(self):
        student = Student(2, "Rohan")
        self.assertEqual(student.average(), 0)

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            Student(0, "Asha", [80])

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            Student(3, "Meera", [120])


if __name__ == "__main__":
    unittest.main()
```

### What this example demonstrates

- Type hints describe the class fields and method return values.
- A dataclass generates the initializer and representation.
- `default_factory=list` gives each student an independent marks list.
- `__post_init__()` validates the object's data.
- Methods implement behavior using the stored data.
- Unit tests check normal, empty, and invalid cases.

Run the tests from the project directory:

```bash
python -m unittest -v
```

---

# Part E — Common Mistakes and Best Practices

## 28. Common Type Hint Mistakes

### Mistake 1: Assuming type hints enforce runtime types

```python
age: int = "twenty"
```

Python normally does not reject this assignment. Use a static type checker and runtime validation where necessary.

### Mistake 2: Confusing `None` with an omitted argument

```python
def greet(name: str | None) -> None:
    print(name)
```

The caller still has to provide an argument. To make it omittable, provide a default:

```python
def greet(name: str | None = None) -> None:
    print(name)
```

### Mistake 3: Using `Any` for everything

This weakens the value of type checking. Prefer specific types or a suitable protocol.

### Mistake 4: Forgetting that external data needs validation

A JSON object, CSV row, or user input does not become valid merely because a variable has a type annotation.

### Mistake 5: Writing inaccurate return annotations

If a function returns `None`, annotate it with `-> None`. If it may return more than one type, describe the alternatives accurately.

## 29. Common Dataclass Mistakes

### Mistake 1: Using a shared mutable default

Incorrect:

```python
# items: list[str] = []
```

Correct:

```python
items: list[str] = field(default_factory=list)
```

### Mistake 2: Putting a default field before a required field

Declare required fields before fields with defaults, unless using an appropriate keyword-only design.

### Mistake 3: Assuming frozen means deeply immutable

`frozen=True` prevents normal reassignment of fields. It does not recursively freeze objects stored inside those fields.

### Mistake 4: Using dataclasses for every class

Dataclasses are especially useful for data containers. A regular class may be clearer for complex object lifecycle or behavior.

### Mistake 5: Forgetting validation

A dataclass does not automatically validate values against annotations. Add validation in `__post_init__()` or use a dedicated validation layer.

## 30. Common Testing Mistakes

### Mistake 1: Testing only the happy path

Include invalid, boundary, and edge cases.

### Mistake 2: Writing tests that depend on one another

Each test should establish its own required state and be independently runnable.

### Mistake 3: Testing implementation details unnecessarily

Focus on observable behavior and requirements. Tests that depend too heavily on internal details can make refactoring difficult.

### Mistake 4: Ignoring exceptions

Test that invalid operations raise the expected exception, not just that valid operations work.

### Mistake 5: Using `assert` for application validation

Assertions may be disabled. Use explicit checks and exceptions for required validation.

### Mistake 6: Making tests depend on live external services

Use controlled test doubles or mocks where appropriate, and reserve real integration tests for cases where integration itself is being tested.

## 31. Quick Reference

### Type hint syntax

| Syntax | Meaning |
|---|---|
| `name: str` | String value |
| `age: int` | Integer value |
| `price: float` | Floating-point value |
| `active: bool` | Boolean value |
| `items: list[int]` | List of integers |
| `record: tuple[str, int]` | Tuple with specified element types |
| `scores: dict[str, float]` | String keys and float values |
| `value: int \| str` | Integer or string |
| `value: str \| None` | String or `None` |
| `Callable[[int], str]` | Callable taking an integer and returning a string |
| `Literal["yes", "no"]` | One of the specified literal values |
| `Any` | Unrestricted type for static checking |
| `object` | General object type; operations need narrowing |

### Dataclass tools

| Tool | Purpose |
|---|---|
| `@dataclass` | Generate common class methods |
| `field()` | Configure an individual field |
| `default_factory` | Create a fresh default value |
| `__post_init__()` | Run post-initialization logic |
| `asdict()` | Convert to dictionary |
| `astuple()` | Convert to tuple |
| `replace()` | Create a copy with selected changes |
| `fields()` | Inspect declared fields |
| `is_dataclass()` | Check dataclass status |

### Testing tools

| Tool | Purpose |
|---|---|
| `unittest.TestCase` | Base class for unittest test cases |
| `assertEqual()` | Compare expected and actual values |
| `assertRaises()` | Check expected exceptions |
| `setUp()` | Prepare state before each test |
| `tearDown()` | Clean up after each test |
| `unittest.main()` | Run unittest tests |
| `pytest` | Third-party testing framework |
| `pytest.raises()` | Check exceptions in pytest |
| `pytest.mark.parametrize` | Run one test with multiple input sets |
| `pytest.fixture` | Provide reusable test setup or data |
| `unittest.mock.Mock` | Create a controllable mock object |

---

# Part F — Practical Tasks

## 32. Tasks to Implement

Complete these tasks in your `practice.py` file. For larger tasks, you may create separate files and test files inside the Day-29 folder.

### Task 1 — Add Type Hints to Existing Functions

Take at least five functions from earlier days and add:

- Parameter annotations.
- Return annotations.
- Appropriate collection types.
- `None` annotations where required.

Check whether the annotations accurately describe the functions' behavior.

### Task 2 — Typed Calculator

Create a calculator with functions for:

- Addition.
- Subtraction.
- Multiplication.
- Division.
- Modulus.

Add type hints to every function. Handle division by zero with an appropriate exception.

### Task 3 — Student Dataclass

Create a `Student` dataclass with:

- Student ID.
- Name.
- Course.
- Marks.
- A method to calculate average marks.
- A method to determine pass/fail status.

Validate the ID, name, and marks.

### Task 4 — Product Dataclass

Create a `Product` dataclass with:

- Product ID.
- Name.
- Price.
- Quantity.
- Category.

Add methods to calculate total inventory value and update stock.

### Task 5 — Expense Dataclass

Create an `Expense` dataclass with:

- Expense ID.
- Title.
- Amount.
- Category.
- Date.
- Tags.

Use `default_factory` for tags. Validate that the amount is positive.

### Task 6 — Typed Dictionary

Use `TypedDict` to describe a dictionary representing an employee. Include fields such as employee ID, name, department, and salary.

Write a function that accepts this structure and prints a formatted employee summary.

### Task 7 — Generic Function

Create a generic function that returns the first item of a list. Add a suitable type variable so that the return type corresponds to the list's element type.

Decide how the function should handle an empty list.

### Task 8 — Unit Test a Calculator

Create a calculator module and a separate test file using `unittest`.

Test:

- Positive numbers.
- Negative numbers.
- Zero.
- Decimal values.
- Division by zero.

### Task 9 — Test a Student Class

Write tests for a student class or dataclass.

Test:

- Correct average calculation.
- Empty marks.
- Invalid marks.
- Invalid student ID.
- Pass/fail result.

### Task 10 — Parametrized Tests with pytest

Install pytest and create a parametrized test for a function that checks whether a number is even.

Include positive, negative, and zero values.

### Task 11 — Test File Handling

Write a function that saves text to a file and another function that reads it.

Test normal file operations and missing-file behavior. Use a temporary directory or temporary file so that tests do not modify important personal files.

### Task 12 — Test a JSON Converter

Create a function that converts a Python dictionary into JSON text and another that reads JSON text.

Test valid data and invalid JSON input.

### Task 13 — Frozen Dataclass

Create a `Coordinate` dataclass with `frozen=True`.

Try changing a field and observe the exception. Explain what frozen dataclasses prevent and what they do not guarantee.

### Task 14 — Dataclass Serialization

Create a dataclass for a student or product and use `asdict()` to convert it into a dictionary.

Write a function that serializes the result to JSON. Consider how you will handle values such as `date` that are not directly JSON serializable by default.

### Task 15 — Mini Tested Application

Build a small inventory manager using:

- Type hints.
- Dataclasses.
- Validation.
- Separate functions for business operations.
- Unit tests.

At minimum, support adding products, updating quantities, finding products, and calculating total inventory value.

---

# Part G — Independent Practice Questions

## 33. Type Hint Questions

1. What are type hints in Python?
2. Why are type hints useful in larger projects?
3. Do type hints enforce types at runtime?
4. How do you annotate a variable as an integer?
5. How do you annotate a function parameter?
6. How do you annotate a function's return type?
7. What does `-> None` mean?
8. How do you annotate a list of strings?
9. How do you annotate a dictionary with string keys and integer values?
10. How do you annotate a tuple containing a string and an integer?
11. What is a union type?
12. What is the difference between `int | str` and `Any`?
13. What does `str | None` mean?
14. What is the difference between an optional value and an optional function argument?
15. What is a type alias?
16. What is the purpose of `Callable`?
17. What is `Literal` used for?
18. What is `TypedDict`?
19. What is a `Protocol`?
20. What is structural typing?
21. What is a `TypeVar`?
22. What is a generic function?
23. What is type narrowing?
24. How does `isinstance()` help with type narrowing?
25. What is the purpose of mypy or Pyright?
26. What is the difference between static type checking and runtime validation?
27. Why should `Any` be used carefully?
28. What is the difference between `object` and `Any`?
29. When would you use a protocol instead of requiring a particular class?
30. Why should data from JSON or user input be validated even when it has type hints?

## 34. Dataclass Questions

31. What is a dataclass?
32. Which module provides dataclasses?
33. What does the `@dataclass` decorator generate by default?
34. What is the purpose of field annotations in a dataclass?
35. What happens if a default-valued field appears before a required field?
36. What is `field()` used for?
37. Why is `default_factory` needed for mutable defaults?
38. What is the purpose of `__post_init__()`?
39. What does `frozen=True` do?
40. Does a frozen dataclass guarantee deep immutability?
41. What does `order=True` enable?
42. What does `slots=True` do?
43. What is the purpose of `asdict()`?
44. What is the purpose of `astuple()`?
45. How does `replace()` work?
46. What information does `fields()` return?
47. What does `is_dataclass()` check?
48. When should you choose a dataclass over a regular class?
49. Can a dataclass contain methods?
50. How can you exclude a field from the generated representation?
51. How can you prevent a field from being accepted in the generated initializer?
52. What is the difference between equality and identity when comparing objects?
53. How can a dataclass validate its field values?
54. What limitations should you consider when using dataclasses?

## 35. Testing Questions

55. What is software testing?
56. Why is testing important?
57. What is unit testing?
58. What is integration testing?
59. What is system testing?
60. What is regression testing?
61. What is the difference between manual and automated testing?
62. What is an assertion?
63. Why should `assert` not be used for essential application validation?
64. What is Python's `unittest` module?
65. Why do unittest test classes inherit from `unittest.TestCase`?
66. Why should test method names begin with `test_`?
67. What does `assertEqual()` check?
68. What does `assertRaises()` check?
69. What is the purpose of `setUp()`?
70. What is the purpose of `tearDown()`?
71. How can you run unittest tests from the command line?
72. What is pytest?
73. How is a basic pytest test different from a unittest test?
74. How do you run pytest?
75. What is parametrized testing?
76. What is a pytest fixture?
77. What is mocking?
78. When should external dependencies be mocked?
79. What is the difference between testing a normal case and a boundary case?
80. Why should tests be independent?
81. Why should tests avoid depending on live external services unnecessarily?
82. What should you test when a function can raise an exception?
83. What is the difference between a test failure and an error?
84. How can tests help during refactoring?
85. What makes a test reliable and maintainable?

---

# Part H — Interview and Revision Questions

## 36. Conceptual Questions

1. Explain Python's dynamic typing and how type hints complement it.
2. Are Python type annotations evaluated or enforced at runtime?
3. Explain the difference between `Any` and `object`.
4. Compare `Optional[str]` and `str | None`.
5. Explain how type narrowing works with an example.
6. What is the difference between `TypedDict` and a dataclass?
7. Explain structural typing and protocols.
8. What problem do generics solve?
9. Explain the purpose of `TypeVar`.
10. How would you introduce type checking into an existing Python project?
11. Explain how dataclasses reduce boilerplate.
12. Which methods are generated by a dataclass by default?
13. Why should mutable defaults use `default_factory`?
14. Explain the purpose of `__post_init__()`.
15. Compare `frozen=True` with a normal dataclass.
16. Does `frozen=True` make nested lists or dictionaries immutable?
17. Explain the difference between a dataclass and a named tuple.
18. When would you prefer a regular class over a dataclass?
19. Compare unit, integration, and system testing.
20. What is regression testing and why is it important?
21. Explain the structure of a unittest test case.
22. Compare unittest and pytest.
23. Explain parametrized tests and fixtures in pytest.
24. What is mocking and why is it useful?
25. What is the difference between static type checking and automated testing?

## 37. Practical Coding Questions

26. Write a function with type hints that accepts a list of integers and returns the largest value.
27. Write a function that accepts an integer or string ID and returns a normalized string.
28. Define a `TypedDict` for a book record.
29. Write a generic function that returns the last element of a list.
30. Create a protocol for objects that can save data.
31. Create a dataclass for an employee with a default department.
32. Create a dataclass with a list field using `default_factory`.
33. Create a frozen dataclass for a 2D point.
34. Use `__post_init__()` to validate a bank account's opening balance.
35. Use `asdict()` to convert a dataclass into a dictionary.
36. Use `replace()` to create an updated copy of a dataclass object.
37. Write a unittest for a function that checks whether a number is prime.
38. Write a test that verifies a function raises `ValueError`.
39. Write parametrized pytest tests for a temperature conversion function.
40. Write a fixture that supplies sample employee records.
41. Test a function that reads a missing file.
42. Mock an email-sending dependency and verify that it was called.
43. Write tests for an inventory manager's stock update operation.
44. Design test cases for a function that calculates an average.
45. Add type hints, dataclasses, and tests to a small application you previously built.

---

# 38. Final Revision Summary

- Type hints document expected types for variables, parameters, and return values.
- Python generally does not enforce type hints at runtime.
- Built-in collection annotations include `list[int]`, `tuple[str, int]`, and `dict[str, float]`.
- Union types represent alternatives, such as `int | str`.
- `str | None` means a string or `None`; a default value determines whether an argument can be omitted.
- `Callable`, `Literal`, `TypedDict`, `Protocol`, and `TypeVar` support more expressive annotations.
- Static type checkers such as mypy and Pyright can detect many likely type errors.
- Dataclasses simplify classes that mainly store structured data.
- `default_factory` creates a separate mutable default for each instance.
- `__post_init__()` supports validation and post-initialization processing.
- `frozen=True` prevents normal field reassignment but does not guarantee deep immutability.
- `asdict()`, `astuple()`, `replace()`, `fields()`, and `is_dataclass()` are useful dataclass helpers.
- Testing checks whether software behaves as expected.
- `unittest` is included in the standard library; pytest is a popular third-party framework.
- Test normal cases, boundary cases, invalid inputs, and expected exceptions.
- Fixtures and mocks help organize tests and control dependencies.
- Good tests are focused, independent, repeatable, and based on observable behavior.

**Day 29 connects code clarity, structured data, and reliability.** Use type hints to communicate intent, dataclasses to model records cleanly, and automated tests to verify that your program continues to work as it evolves.
