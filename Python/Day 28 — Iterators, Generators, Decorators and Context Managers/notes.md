# Day 28 — Iterators, Generators, Decorators and Context Managers

## 1. Introduction

Python provides several features that help you write reusable, memory-efficient, and well-structured programs. Four important concepts are:

1. **Iterators:** Objects that produce values one at a time.
2. **Generators:** A convenient way to create iterators using `yield`.
3. **Decorators:** Functions or callable objects that extend or modify the behavior of other functions or methods.
4. **Context managers:** Objects that manage setup and cleanup around a block of code, commonly used with the `with` statement.

These concepts appear throughout Python's standard library and in real applications. File objects, generator expressions, `enumerate()`, `zip()`, decorators such as `@property`, and the `with open(...)` statement all connect to these ideas.

---

# Part A — Iterables and Iterators

## 2. What Is an Iterable?

An **iterable** is an object that can provide its elements one at a time. In Python, an object is iterable if it can return an iterator, usually through `iter(obj)`.

Common iterables include:

- Lists
- Tuples
- Strings
- Dictionaries
- Sets
- Files
- Ranges
- Generator objects

Example:

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

A `for` loop works with an iterable by obtaining an iterator and requesting its values one at a time.

### The `iter()` built-in function

`iter()` obtains an iterator from an iterable.

Syntax:

```python
iterator = iter(iterable)
```

Example:

```python
names = ["Aarav", "Meera", "Rohan"]

name_iterator = iter(names)

print(name_iterator)
```

The exact representation of an iterator may vary. The important point is that `name_iterator` can produce the sequence's values.

## 3. What Is an Iterator?

An **iterator** is an object that represents a stream of values. It returns one item at a time and remembers its current position.

An iterator follows the iterator protocol:

- It implements `__iter__()`, which returns the iterator itself.
- It implements `__next__()`, which returns the next value.
- When no values remain, `__next__()` raises `StopIteration`.

Example:

```python
numbers = [10, 20, 30]
iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Output:

```text
10
20
30
```

Calling `next()` again raises `StopIteration` because the iterator is exhausted.

## 4. The `next()` Function

The `next()` built-in function requests the next item from an iterator.

Syntax:

```python
next(iterator)
next(iterator, default)
```

- `iterator`: The iterator to advance.
- `default`: Optional value returned if the iterator is exhausted.
- Without a default, exhaustion raises `StopIteration`.

Example:

```python
numbers = iter([10, 20])

print(next(numbers))
print(next(numbers))
print(next(numbers, "No more values"))
```

Output:

```text
10
20
No more values
```

The default form is useful when you want to handle exhaustion without writing an explicit `try`/`except StopIteration` block.

## 5. Iterable vs Iterator

| Feature | Iterable | Iterator |
|---|---|---|
| Meaning | Can provide an iterator | Produces values one at a time |
| Main protocol | `__iter__()` | `__iter__()` and `__next__()` |
| Typical example | List, tuple, string | Iterator returned by `iter()` |
| Can be restarted? | Usually by requesting a new iterator | Usually no; an exhausted iterator stays exhausted |
| Stores current iteration position? | Not necessarily | Yes |

Example:

```python
numbers = [1, 2, 3]

iterator1 = iter(numbers)
iterator2 = iter(numbers)

print(next(iterator1))  # 1
print(next(iterator1))  # 2

print(next(iterator2))  # 1
```

The list is reusable and can provide multiple independent iterators. Each iterator maintains its own position.

## 6. How a `for` Loop Works Internally

A loop such as:

```python
for item in [10, 20, 30]:
    print(item)
```

is conceptually similar to:

```python
items = iter([10, 20, 30])

while True:
    try:
        item = next(items)
    except StopIteration:
        break

    print(item)
```

This is a simplified illustration of the iteration protocol. Python handles the iterator setup and exhaustion automatically in a `for` loop.

## 7. Building a Custom Iterator

You can create your own iterator by implementing `__iter__()` and `__next__()`.

Example: Count from a starting number to an ending number.

```python
class CountUp:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration

        value = self.current
        self.current += 1
        return value


counter = CountUp(1, 5)

for number in counter:
    print(number)
```

Output:

```text
1
2
3
4
5
```

### Understanding the implementation

- `__init__()` stores the current state.
- `__iter__()` returns the iterator itself.
- `__next__()` checks whether more values are available.
- When exhausted, `__next__()` raises `StopIteration`.
- Otherwise, it returns the current value and advances the state.

### Important point: Iterators are stateful

The iterator stores its current position. Once it is exhausted, it normally remains exhausted.

```python
counter = CountUp(1, 3)

print(list(counter))
print(list(counter))
```

The first conversion consumes the iterator. The second conversion produces an empty list.

If you want an object that can create a fresh iterator each time, separate the iterable from the iterator rather than making the collection itself a one-use iterator.

## 8. Creating a Re-Iterable Custom Class

A common design is to make the class iterable by returning a new iterator each time.

```python
class NumberRange:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __iter__(self):
        current = self.start

        while current <= self.end:
            yield current
            current += 1


numbers = NumberRange(1, 3)

print(list(numbers))
print(list(numbers))
```

This object can be iterated over more than once because each call to `__iter__()` begins a fresh iteration.

This example uses `yield`, which is explained in the generator section.

---

# Part B — Generators

## 9. What Is a Generator?

A **generator** is a special kind of iterator that produces values lazily, one at a time.

Generators are commonly created using:

- Generator functions containing `yield`.
- Generator expressions.

A generator does not need to build and store every result in a list before iteration begins. This can reduce memory usage when working with large sequences or streams of data.

## 10. Generator Functions and `yield`

A generator function looks like a normal function but uses `yield` to produce values.

```python
def generate_numbers():
    yield 10
    yield 20
    yield 30


numbers = generate_numbers()

print(numbers)
print(next(numbers))
print(next(numbers))
print(next(numbers))
```

Calling `generate_numbers()` does not immediately execute the entire function. It returns a generator object.

Each call to `next()` resumes execution until the next `yield`.

### How `yield` works

Consider:

```python
def sample():
    print("Start")
    yield 1

    print("Continue")
    yield 2

    print("Finish")


generator = sample()

print(next(generator))
print(next(generator))
```

Execution:

1. Calling `sample()` creates a generator object; the function body has not yet run.
2. The first `next()` begins execution, prints `Start`, and pauses at `yield 1`.
3. The second `next()` resumes after the first `yield`, prints `Continue`, and pauses at `yield 2`.
4. A further `next()` resumes execution, prints `Finish`, and the generator finishes with `StopIteration`.

The generator remembers its local variables and execution position while paused.

## 11. `return` vs `yield`

| Feature | `return` | `yield` |
|---|---|---|
| Purpose | Return a final result | Produce a value and pause |
| Function execution | Ends the function | Suspends the generator |
| State | Function call ends | Local state is preserved |
| Repeated values | Not through one normal call | Can produce multiple values |
| Result of calling function | Returned value | Generator object, if function contains `yield` |

Example:

```python
def normal_function():
    return 10


def generator_function():
    yield 10
    yield 20


print(normal_function())

for value in generator_function():
    print(value)
```

A generator function can also use `return` to indicate that it has finished. The returned value becomes the value carried by the resulting `StopIteration` exception, rather than another yielded item.

## 12. Generator State and Lazy Evaluation

Generators use **lazy evaluation**: values are calculated when requested, rather than all at once.

Example:

```python
def squares(limit):
    for number in range(1, limit + 1):
        print("Calculating:", number)
        yield number ** 2


results = squares(3)

print("Generator created")
print(next(results))
print(next(results))
```

Only the requested values are calculated. The third value is not calculated until iteration requests it.

### Why lazy evaluation is useful

- Reduces memory use for large sequences.
- Avoids unnecessary calculations.
- Supports processing streams of data.
- Allows pipelines of transformations.
- Can represent sequences that are too large to store completely.

A generator is not automatically faster than a list. Its main benefit is often reduced memory use and deferred computation.

## 13. Generator Expressions

A generator expression is similar to a list comprehension but uses parentheses instead of square brackets.

List comprehension:

```python
squares_list = [number ** 2 for number in range(1, 6)]
```

Generator expression:

```python
squares_generator = (number ** 2 for number in range(1, 6))
```

Compare them:

| List comprehension | Generator expression |
|---|---|
| Uses `[]` | Uses `()` |
| Creates a list immediately | Creates a generator |
| Stores all generated results | Produces results on demand |
| Can be indexed | Does not support ordinary indexing |
| Reusable as a list | A generator is normally consumed once |

Example:

```python
squares = (number ** 2 for number in range(1, 6))

for square in squares:
    print(square)
```

## 14. Generator Expressions with Built-in Functions

Generator expressions work well with functions that consume iterables.

```python
numbers = [10, 20, 30, 40]

total = sum(number for number in numbers)
largest = max(number for number in numbers)
all_positive = all(number > 0 for number in numbers)

print(total)
print(largest)
print(all_positive)
```

For example, `sum(number for number in numbers)` avoids creating a separate intermediate list.

## 15. `yield from`

`yield from` delegates iteration to another iterable or generator.

Without `yield from`:

```python
def combined():
    for value in [1, 2, 3]:
        yield value

    for value in [4, 5, 6]:
        yield value
```

Using `yield from`:

```python
def combined():
    yield from [1, 2, 3]
    yield from [4, 5, 6]


print(list(combined()))
```

`yield from` can also delegate to another generator:

```python
def letters():
    yield "A"
    yield "B"


def all_values():
    yield 1
    yield from letters()
    yield 2


print(list(all_values()))
```

It is useful for composing generators and delegating iteration logic.

## 16. Generator `send()`, `throw()`, and `close()`

Generator objects support additional methods that allow communication with or control over a running generator.

### `send(value)`

`send()` resumes a generator and sends a value to the suspended `yield` expression.

```python
def receiver():
    value = yield "Ready"
    print("Received:", value)
    yield "Done"


gen = receiver()

print(next(gen))
print(gen.send("Hello"))
```

The first `next()` starts the generator and advances it to the first `yield`. A non-`None` value cannot normally be sent to a just-started generator.

### `throw(exception)`

`throw()` raises an exception at the point where the generator is suspended.

```python
def generator():
    try:
        yield 1
    except ValueError:
        yield "Handled ValueError"


gen = generator()

print(next(gen))
print(gen.throw(ValueError))
```

### `close()`

`close()` asks the generator to stop. It raises `GeneratorExit` at the suspended point. A `finally` block can be used for cleanup.

```python
def generator():
    try:
        yield 1
        yield 2
    finally:
        print("Generator cleanup")


gen = generator()
print(next(gen))
gen.close()
```

These methods are useful in advanced generator workflows. Most everyday generator code only needs `yield` and iteration.

## 17. Practical Generator Examples

### Generate even numbers

```python
def even_numbers(limit):
    for number in range(0, limit + 1, 2):
        yield number


for value in even_numbers(10):
    print(value)
```

### Generate Fibonacci numbers

```python
def fibonacci(count):
    a, b = 0, 1

    for _ in range(count):
        yield a
        a, b = b, a + b


print(list(fibonacci(10)))
```

### Read a large file line by line

```python
def read_lines(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")


for line in read_lines("large_file.txt"):
    print(line)
```

The file is read incrementally rather than loading all lines into memory at once. The file remains open while the generator is being iterated; consuming or closing the generator allows its `with` block to finish.

---

# Part C — Decorators

## 18. What Is a Decorator?

A **decorator** is a callable that takes another callable and returns a callable, usually extending or modifying its behavior.

Decorators are often used for:

- Logging.
- Timing function execution.
- Authentication and authorization checks.
- Input validation.
- Caching.
- Reusable behavior around function calls.

Python's decorator syntax uses `@`.

## 19. Functions Are First-Class Objects

In Python, functions are objects. They can be:

- Assigned to variables.
- Passed as arguments.
- Returned from other functions.
- Stored in data structures.

Example:

```python
def greet():
    print("Hello")


another_name = greet

another_name()
```

Both names refer to the same function object.

## 20. Passing a Function as an Argument

```python
def greet():
    print("Hello")


def execute_function(function):
    function()


execute_function(greet)
```

Notice that `greet` is passed without parentheses. Writing `greet()` would call it immediately and pass its return value instead.

## 21. Returning a Function from Another Function

```python
def outer():
    def inner():
        print("Inside inner function")

    return inner


result = outer()
result()
```

The `outer()` function returns the `inner` function object. This pattern is the foundation of many decorators.

## 22. Creating a Simple Decorator

```python
def my_decorator(function):
    def wrapper():
        print("Before function call")
        function()
        print("After function call")

    return wrapper


def greet():
    print("Hello")


greet = my_decorator(greet)
greet()
```

Output:

```text
Before function call
Hello
After function call
```

The decorator receives the original function, defines a wrapper, and returns that wrapper.

## 23. Using the `@` Decorator Syntax

Python provides shorter syntax for applying decorators.

```python
def my_decorator(function):
    def wrapper():
        print("Before function call")
        function()
        print("After function call")

    return wrapper


@my_decorator
def greet():
    print("Hello")


greet()
```

This is equivalent to:

```python
def greet():
    print("Hello")


greet = my_decorator(greet)
```

The decorator is applied when the decorated function is defined.

## 24. Decorators That Accept Function Arguments

A useful decorator should generally support the arguments accepted by the original function.

Use `*args` and `**kwargs` in the wrapper:

```python
def my_decorator(function):
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = function(*args, **kwargs)
        print("After function call")
        return result

    return wrapper


@my_decorator
def add(a, b):
    return a + b


print(add(10, 20))
```

Important details:

- `*args` collects extra positional arguments into a tuple.
- `**kwargs` collects extra keyword arguments into a dictionary.
- `function(*args, **kwargs)` forwards the received arguments.
- Returning `result` preserves the original function's return value.

If the wrapper does not return the result, the decorated function may unexpectedly return `None`.

## 25. Preserving Function Metadata with `functools.wraps`

A basic decorator replaces the original function reference with the wrapper. As a result, attributes such as `__name__` and `__doc__` may describe the wrapper instead of the original function.

Use `functools.wraps`:

```python
from functools import wraps


def my_decorator(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = function(*args, **kwargs)
        print("After function call")
        return result

    return wrapper


@my_decorator
def greet(name):
    """Greet a person."""
    print(f"Hello, {name}")


greet("Aarav")

print(greet.__name__)
print(greet.__doc__)
```

`@wraps(function)` copies important metadata and sets the wrapper's `__wrapped__` reference to the original function.

Use `wraps` in most function decorators.

## 26. Decorator with Its Own Arguments

Sometimes a decorator needs configuration.

This requires another outer function that accepts the decorator's configuration and returns the actual decorator.

```python
from functools import wraps


def repeat(times):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = function(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(3)
def greet(name):
    print(f"Hello, {name}")


greet("Aarav")
```

The structure has three layers:

1. `repeat(times)` receives decorator configuration.
2. `decorator(function)` receives the function being decorated.
3. `wrapper(*args, **kwargs)` runs when the decorated function is called.

In this example, the wrapped function is called three times and the wrapper returns the result from the final call.

## 27. Practical Decorator Examples

### Logging function calls

```python
from functools import wraps


def log_call(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"Calling {function.__name__}")
        result = function(*args, **kwargs)
        print(f"Finished {function.__name__}")
        return result

    return wrapper


@log_call
def multiply(a, b):
    return a * b


print(multiply(4, 5))
```

### Measure execution time

```python
from functools import wraps
from time import perf_counter


def measure_time(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            print(f"{function.__name__}: {elapsed:.6f} seconds")

    return wrapper


@measure_time
def calculate():
    return sum(range(1_000_000))


print(calculate())
```

The `finally` block ensures timing output is produced even if the decorated function raises an exception. This decorator measures elapsed time; it does not make the function faster.

### Validate an argument

```python
from functools import wraps


def positive_number(function):
    @wraps(function)
    def wrapper(number):
        if number <= 0:
            raise ValueError("Number must be positive")
        return function(number)

    return wrapper


@positive_number
def square_root_input(number):
    return number ** 0.5


print(square_root_input(25))
```

This example is intentionally limited to one positional argument. A general validation decorator would need a clearly defined way to identify which arguments to validate.

## 28. Stacking Multiple Decorators

Multiple decorators can be applied to one function.

```python
@decorator_one
@decorator_two
def greet():
    print("Hello")
```

This is equivalent to:

```python
greet = decorator_one(decorator_two(greet))
```

The decorator closest to the function is applied first. The outer decorator wraps the result.

Decorator order matters because decorators can change behavior, arguments, return values, or metadata.

## 29. Decorators on Methods

Decorators can also be applied to methods inside classes.

```python
from functools import wraps


def log_method(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"Running {function.__name__}")
        return function(*args, **kwargs)

    return wrapper


class Calculator:
    @log_method
    def add(self, a, b):
        return a + b


calculator = Calculator()
print(calculator.add(10, 20))
```

The wrapper accepts `*args` so it can receive `self` along with the method's other arguments.

### Built-in decorators from earlier topics

Python provides several built-in decorators:

| Decorator | Purpose |
|---|---|
| `@property` | Exposes a method through attribute-style access |
| `@name.setter` | Defines the setter for a property |
| `@classmethod` | Creates a class method |
| `@staticmethod` | Creates a static method |
| `@abstractmethod` | Marks an abstract method |
| `@functools.wraps` | Preserves wrapped function metadata |

---

# Part D — Context Managers

## 30. What Is a Context Manager?

A **context manager** is an object that manages setup and cleanup around a block of code.

The `with` statement is used to work with context managers.

Example:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

The file is automatically closed when the `with` block exits, including when an exception occurs inside the block.

Context managers are useful for:
- Opening and closing files.
- Acquiring and releasing locks.
- Managing database transactions.
- Temporarily changing settings.
- Managing other resources that require cleanup.

## 31. The `with` Statement

General syntax:

```python
with context_manager as resource:
    # Work with resource
    pass
```

The context manager controls what happens when execution enters and exits the block.

The `as` part is optional:

```python
with some_context_manager:
    perform_operation()
```

Multiple context managers can be used in one statement:

```python
with open("input.txt", encoding="utf-8") as source, \
     open("output.txt", "w", encoding="utf-8") as destination:
    destination.write(source.read())
```

For complex statements, parentheses can make formatting easier:

```python
with (
    open("input.txt", encoding="utf-8") as source,
    open("output.txt", "w", encoding="utf-8") as destination
):
    destination.write(source.read())
```

## 32. The Context Manager Protocol

A class-based context manager implements two special methods:

- `__enter__()`: Runs when entering the `with` block. Its return value is assigned to the variable after `as`.
- `__exit__(exc_type, exc_value, traceback)`: Runs when leaving the block, whether normally or because of an exception.

Example:

```python
class MyContext:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Leaving context")


with MyContext() as context:
    print("Inside context")
```

Output:

```text
Entering context
Inside context
Leaving context
```

### Understanding `__exit__()` parameters

| Parameter | Meaning |
|---|---|
| `exc_type` | Exception class, or `None` if no exception occurred |
| `exc_value` | Exception instance, or `None` |
| `traceback` | Traceback object, or `None` |

`__exit__()` is called when the block exits. If it returns a truthy value, an exception raised inside the block is suppressed. If it returns a false value or `None`, the exception propagates normally.

Do not suppress exceptions accidentally.

## 33. A Context Manager That Performs Cleanup

```python
class Resource:
    def __enter__(self):
        print("Acquiring resource")
        return self

    def use(self):
        print("Using resource")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Releasing resource")
        return False


with Resource() as resource:
    resource.use()
```

The cleanup operation runs when the block exits. Returning `False` means exceptions are not suppressed.

A `try`/`finally` block can be used to implement similar cleanup manually, but context managers provide a reusable interface.

## 34. Creating Context Managers with `contextlib`

Python's `contextlib` module provides utilities for creating and working with context managers.

### 34.1 `@contextmanager`

The `@contextmanager` decorator allows a generator function to act as a context manager.

```python
from contextlib import contextmanager


@contextmanager
def simple_context():
    print("Setup")
    try:
        yield "Resource"
    finally:
        print("Cleanup")


with simple_context() as value:
    print("Inside:", value)
```

The code before `yield` runs on entry. The yielded value is assigned to the `as` variable. The code after `yield` runs on exit.

The `try`/`finally` structure ensures cleanup is attempted even if the block raises an exception.

A generator-based context manager must yield exactly once for a normal use of the context manager.

### 34.2 Practical `@contextmanager` example

Temporarily change a setting and restore it afterwards:

```python
from contextlib import contextmanager


@contextmanager
def temporary_setting(settings, key, value):
    old_value = settings.get(key)
    existed = key in settings

    settings[key] = value
    try:
        yield
    finally:
        if existed:
            settings[key] = old_value
        else:
            settings.pop(key, None)


configuration = {"mode": "normal"}

with temporary_setting(configuration, "mode", "debug"):
    print(configuration)

print(configuration)
```

This example preserves whether the key existed before entering the context.

## 35. Useful `contextlib` Utilities

| Utility | Purpose |
|---|---|
| `contextmanager()` | Create a context manager from a generator function |
| `closing()` | Ensure an object's `close()` method is called |
| `suppress()` | Suppress specified exception types inside a block |
| `redirect_stdout()` | Temporarily redirect standard output |
| `redirect_stderr()` | Temporarily redirect standard error |
| `ExitStack()` | Manage a variable number of context managers |
| `nullcontext()` | Provide a context manager that does nothing |
| `aclosing()` | Ensure an asynchronous generator or similar object is closed |

### `closing()`

Use `closing()` when an object provides `close()` but is not itself a context manager.

```python
from contextlib import closing


class ExampleResource:
    def close(self):
        print("Closed")


with closing(ExampleResource()) as resource:
    print("Working")
```

### `suppress()`

Suppress only the exception types that you intentionally consider harmless.

```python
from contextlib import suppress


with suppress(FileNotFoundError):
    with open("optional.txt", encoding="utf-8") as file:
        print(file.read())
```

Other exception types are not suppressed.

### `redirect_stdout()`

```python
from contextlib import redirect_stdout

with open("output.txt", "w", encoding="utf-8") as file:
    with redirect_stdout(file):
        print("This goes into the file")
```

### `ExitStack()`

`ExitStack` is useful when the number of context managers is not known until runtime.

```python
from contextlib import ExitStack


file_names = ["a.txt", "b.txt", "c.txt"]

with ExitStack() as stack:
    files = [
        stack.enter_context(open(name, "w", encoding="utf-8"))
        for name in file_names
    ]

    for file in files:
        file.write("Hello\n")
```

Every successfully entered context is exited when the `ExitStack` block ends, including if an exception occurs.

---

# Part E — Combining the Concepts

## 36. Generator + Context Manager

Generators can process resources incrementally. When a generator uses a context manager, cleanup occurs when iteration completes or the generator is closed.

```python
def read_file_lines(path):
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")


for line in read_file_lines("notes.txt"):
    print(line)
```

If iteration stops early, the generator may remain suspended with the file open until it is closed or finalized. When a generator owns an external resource, make early termination explicit when necessary:

```python
from contextlib import closing


with closing(read_file_lines("notes.txt")) as lines:
    for line in lines:
        print(line)
        if line.startswith("STOP"):
            break
```

`closing()` calls the generator's `close()` method when leaving the block, allowing its `with open(...)` cleanup to run.

## 37. Decorator + Context Manager

A decorator can use a context manager to ensure setup and cleanup around a function call.

```python
from contextlib import contextmanager
from functools import wraps


@contextmanager
def operation_context():
    print("Starting operation")
    try:
        yield
    finally:
        print("Ending operation")


def managed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        with operation_context():
            return function(*args, **kwargs)

    return wrapper


@managed
def process_data():
    print("Processing data")


process_data()
```

This pattern separates resource or operation management from the function's main business logic.

## 38. Generator Pipeline

Generators can be chained to create data-processing pipelines without building intermediate lists.

```python
def numbers(limit):
    for number in range(1, limit + 1):
        yield number


def only_even(values):
    for value in values:
        if value % 2 == 0:
            yield value


def square(values):
    for value in values:
        yield value ** 2


pipeline = square(only_even(numbers(10)))

for value in pipeline:
    print(value)
```

Each stage consumes values from the previous stage and produces its own values lazily.

This pattern is useful for processing large datasets, log streams, and file contents.

---

# Part F — Common Mistakes and Best Practices

## 39. Common Iterator and Generator Mistakes

1. **Confusing iterables and iterators:** A list is iterable; `iter(list)` returns an iterator.
2. **Using an exhausted iterator again:** Once exhausted, an iterator normally produces no more values.
3. **Calling `next()` on a non-iterator:** Call `iter()` first when needed.
4. **Forgetting `StopIteration`:** A custom iterator must signal exhaustion by raising it.
5. **Expecting a generator to execute immediately:** Generator functions begin execution when iteration requests a value.
6. **Using a generator multiple times:** A generator object is normally a one-pass iterator. Create a new one when another pass is required.
7. **Converting every generator to a list unnecessarily:** Doing so removes the memory advantage of lazy iteration.
8. **Forgetting that `yield` pauses execution:** Code after a yield runs only when iteration resumes.
9. **Abandoning a resource-owning generator early:** Close it explicitly when cleanup timing matters.
10. **Using `return` when values should be yielded:** `return` ends the generator rather than producing another iteration item.

## 40. Common Decorator Mistakes

1. **Forgetting `*args` and `**kwargs`:** The wrapper may reject valid calls to the original function.
2. **Not returning the original result:** The decorated function may unexpectedly return `None`.
3. **Not using `functools.wraps`:** Function name, documentation, and other metadata may be lost.
4. **Calling the function while decorating it:** Use `function`, not `function()`, when passing the function object.
5. **Ignoring exceptions:** A wrapper should generally allow exceptions to propagate unless it intentionally handles them.
6. **Misunderstanding decorator order:** Stacked decorators are applied from the function outward.
7. **Using a decorator for unrelated behavior:** Keep decorators focused and predictable.
8. **Assuming a wrapper has the same signature:** `wraps` preserves metadata and provides `__wrapped__`, but a generic wrapper still has its own runtime signature unless additional signature handling is used.

## 41. Common Context Manager Mistakes

1. **Forgetting cleanup:** Resources may remain open if cleanup is not guaranteed.
2. **Returning a truthy value from `__exit__()` accidentally:** This suppresses exceptions from the block.
3. **Putting cleanup after `yield` without `finally`:** Cleanup may not happen as intended if control flow is interrupted.
4. **Yielding more than once in a `@contextmanager` function:** A generator context manager must yield exactly once for a normal `with` use.
5. **Suppressing too many exceptions:** Catch or suppress only exceptions that are intentionally handled.
6. **Assuming `as` receives the context manager itself:** It receives the value returned by `__enter__()`.
7. **Ignoring early generator termination:** Explicitly close resource-owning generators when required.

## 42. Best Practices

- Use `for` loops for ordinary iteration rather than manually calling `next()` unless manual control is needed.
- Use generators when producing a stream of values or when avoiding a large intermediate collection is beneficial.
- Keep generator functions focused on one transformation or source of data.
- Use generator expressions for short, simple lazy computations.
- Document whether an iterator or generator is one-pass.
- Use `functools.wraps` in function decorators.
- Preserve the wrapped function's return value and normal exception behavior.
- Keep decorators small and focused.
- Use `with` for resources that need deterministic cleanup.
- Use `try`/`finally` in custom context managers to make cleanup reliable.
- Suppress exceptions only when there is a clear reason.
- Prefer standard-library context managers where they already solve the problem.
- Test normal execution, exceptional execution, and early termination paths.

---

# Part G — Quick Reference

## 43. Iterator and Generator Reference

| Feature | Syntax / function | Purpose |
|---|---|---|
| Obtain iterator | `iter(obj)` | Get an iterator from an iterable |
| Get next item | `next(iterator)` | Advance iterator |
| Default on exhaustion | `next(iterator, default)` | Avoid `StopIteration` |
| Iterator method | `__iter__()` | Return iterator |
| Next-item method | `__next__()` | Return next value |
| Generator keyword | `yield value` | Produce a value and pause |
| Delegate iteration | `yield from iterable` | Yield values from another iterable |
| Generator expression | `(x for x in data)` | Create a generator lazily |
| Send a value | `generator.send(value)` | Resume and send data |
| Raise in generator | `generator.throw(exc)` | Inject an exception |
| Close generator | `generator.close()` | Request generator termination |

## 44. Decorator Reference

| Feature | Syntax | Purpose |
|---|---|---|
| Basic decorator | `@decorator` | Wrap or modify a callable |
| Wrapper arguments | `*args, **kwargs` | Forward arbitrary arguments |
| Preserve metadata | `@wraps(function)` | Preserve useful function metadata |
| Decorator arguments | `@decorator(value)` | Configure a decorator |
| Multiple decorators | Stacked `@` lines | Apply multiple wrappers |

## 45. Context Manager Reference

| Feature | Syntax / method | Purpose |
|---|---|---|
| Use context manager | `with manager as value:` | Manage a block |
| Enter block | `__enter__()` | Set up and return a value |
| Exit block | `__exit__(exc_type, exc, tb)` | Clean up and optionally suppress exception |
| Generator context manager | `@contextmanager` | Create manager using `yield` |
| Close resource | `closing(obj)` | Call `obj.close()` |
| Suppress selected errors | `suppress(ErrorType)` | Ignore selected exceptions |
| Manage many contexts | `ExitStack()` | Enter a variable number of contexts |

---

# Part H — Practical Tasks

Complete these tasks in your `practice.py` file. Try implementing them independently before looking for alternative solutions.

## Task 1: Custom Iterator

Create a `Countdown` class that:
- Accepts a starting number.
- Implements `__iter__()` and `__next__()`.
- Produces values down to zero.
- Raises `StopIteration` after the final value.

Test it with a `for` loop and with manual calls to `next()`.

## Task 2: Reusable Iterable

Create a `NumberSequence` class that stores a start and end value. Its `__iter__()` should return a fresh iterator each time so the same object can be iterated over repeatedly.

## Task 3: Fibonacci Generator

Write a generator that yields Fibonacci numbers. Accept a count so the generator produces exactly that many values.

Test it with `next()` and with a `for` loop.

## Task 4: Prime Number Generator

Create a generator that yields prime numbers within a specified range. Avoid storing all prime numbers in a list.

## Task 5: Generator Expression Practice

Given a list of numbers:
- Generate their squares.
- Generate only the even numbers.
- Generate numbers divisible by both 3 and 5.
- Calculate the sum of squares using a generator expression.

Compare the memory-oriented behavior of a list comprehension and a generator expression.

## Task 6: File Line Generator

Create a generator that reads a text file line by line. Add an option to yield only non-empty lines.

Use UTF-8 encoding and ensure the file is closed correctly.

## Task 7: Generator Pipeline

Create separate generators to:
- Produce integers in a range.
- Filter even integers.
- Square the remaining values.
- Filter values greater than a threshold.

Connect them into one pipeline without creating intermediate lists.

## Task 8: Logging Decorator

Create a decorator that prints:
- Function name.
- Positional arguments.
- Keyword arguments.
- Return value.

Use `functools.wraps` and preserve the original return value.

## Task 9: Timing Decorator

Create a decorator that measures the execution time of a function using `time.perf_counter()`.

Test it with a function that performs a calculation and with a function that raises an exception. Ensure the timing output is produced in both cases.

## Task 10: Repeat Decorator

Create a decorator factory that accepts a repeat count and executes a function that many times.

Test it with a function that prints a message and another that returns a value. Decide and document what the wrapper should return.

## Task 11: Validation Decorator

Create a decorator that validates function arguments before execution. Start with a simple function that accepts one positive number, then extend your design to support keyword arguments.

## Task 12: Custom Context Manager

Create a class-based context manager that:
- Prints a setup message in `__enter__()`.
- Returns a useful object or value.
- Prints a cleanup message in `__exit__()`.
- Does not suppress exceptions.

Test both normal and exceptional execution.

## Task 13: Generator-Based Context Manager

Use `contextlib.contextmanager` to create a context manager that temporarily changes a value in a dictionary and restores its previous state after the block.

Test the behavior when an exception occurs inside the block.

## Task 14: Multiple Resource Manager

Use `ExitStack` to open a list of files whose names are collected at runtime. Write a line to each file and verify that all files are closed after leaving the block.

## Task 15: Mini Project — Large Log File Analyzer

Build a small log analyzer using generators and decorators.

Requirements:
- Read a log file line by line.
- Filter lines containing a selected keyword.
- Count matching lines without loading the entire file into memory.
- Use a decorator to log the start and end of analysis.
- Use a context manager to manage the file.
- Display the total matching line count and optionally matching lines.

Keep the processing pipeline lazy wherever practical.

---

# Part I — Independent Practice Questions

Try these questions independently. Write code for programming tasks and use small experiments to understand behavior.

## A. Iterables and Iterators

1. What is an iterable?
2. What is an iterator?
3. Explain the difference between an iterable and an iterator.
4. Name five built-in iterable types in Python.
5. What does `iter()` do?
6. What does `next()` do?
7. What happens when an iterator is exhausted?
8. What is `StopIteration`?
9. Explain the iterator protocol.
10. Why does a list support multiple independent iterations?
11. Why is an iterator usually one-pass?
12. Create a custom iterator that counts from 1 to 10.
13. Create a custom iterator that returns every second number in a range.
14. Implement a custom iterator that yields characters from a string in reverse order.
15. Explain how a `for` loop uses the iterator protocol.

## B. Generators

16. What is a generator?
17. What is a generator function?
18. What does `yield` do?
19. What happens when a generator function is called?
20. Explain how a generator preserves its execution state.
21. What is the difference between `return` and `yield`?
22. What is lazy evaluation?
23. What is a generator expression?
24. Compare a generator expression with a list comprehension.
25. What is the purpose of `yield from`?
26. What does `send()` do?
27. Why must a generator normally be started before sending a non-`None` value?
28. What does `throw()` do?
29. What does `close()` do?
30. Create a generator that yields the first `n` natural numbers.
31. Create a Fibonacci generator.
32. Create a generator that yields prime numbers.
33. Create a generator that reads a file one line at a time.
34. Explain why converting a large generator to a list may be undesirable.
35. When would a list be preferable to a generator?

## C. Decorators

36. What is a decorator?
37. What does it mean that functions are first-class objects?
38. How can a function be passed as an argument?
39. How can a function return another function?
40. What is a wrapper function?
41. What does the `@` syntax do?
42. How is `@decorator` related to reassignment of a function name?
43. Why should a wrapper often accept `*args` and `**kwargs`?
44. Why should a wrapper return the wrapped function's result?
45. What problem does `functools.wraps` solve?
46. What is a decorator factory?
47. Explain the three layers in a decorator that accepts arguments.
48. How does decorator stacking work?
49. Does decorator order matter?
50. Create a decorator that prints a message before and after a function call.
51. Create a decorator that measures execution time.
52. Create a decorator that validates an argument.
53. Create a decorator that logs a function's name and arguments.
54. Explain how decorators work with instance methods.
55. Name three built-in decorators in Python.

## D. Context Managers

56. What is a context manager?
57. What is the purpose of the `with` statement?
58. Explain the context manager protocol.
59. What does `__enter__()` do?
60. What does `__exit__()` do?
61. What are the three exception-related arguments of `__exit__()`?
62. What does the return value of `__exit__()` control?
63. What value is assigned to the variable after `as`?
64. How can a class-based context manager be created?
65. What does `@contextmanager` provide?
66. Why is `try`/`finally` useful in a generator-based context manager?
67. What does `contextlib.suppress()` do?
68. What is the purpose of `closing()`?
69. When is `ExitStack` useful?
70. Create a context manager that prints setup and cleanup messages.
71. Create a context manager that temporarily changes a configuration value.
72. Demonstrate that cleanup occurs when an exception is raised inside a `with` block.

## E. Integrated Understanding

73. How can a generator reduce memory use when reading a large file?
74. What can happen if a generator that owns a file is abandoned before exhaustion?
75. How can `contextlib.closing()` help with a resource-owning generator?
76. How can a decorator use a context manager?
77. What is a generator pipeline?
78. Why are intermediate lists sometimes unnecessary in a data-processing pipeline?
79. Compare an iterator class and a generator function.
80. Describe a real application where iterators, generators, decorators, and context managers could work together.

---

# Part J — Interview and Revision Questions

## Iterators

1. What is the difference between an iterable and an iterator?
2. What methods are required by the iterator protocol?
3. What is the role of `iter()`?
4. What is the role of `next()`?
5. What exception signals that an iterator has no more values?
6. Why are iterators considered stateful?
7. Can an exhausted iterator be restarted?
8. How would you implement a custom iterator?
9. How does a `for` loop work internally?
10. Why can a list be iterated over multiple times while a list iterator is normally consumed once?

## Generators

11. What is a generator in Python?
12. How is a generator function different from a normal function?
13. What is the difference between `yield` and `return`?
14. When does a generator function begin executing?
15. How does a generator preserve local variables between yields?
16. What is lazy evaluation?
17. What are the advantages of generators?
18. What are the limitations of generators compared with lists?
19. What is a generator expression?
20. How does a generator expression differ from a list comprehension?
21. What is `yield from`?
22. What are `send()`, `throw()`, and `close()`?
23. How would you read a very large file efficiently?
24. What happens when a generator raises `StopIteration` through normal completion?
25. How can you ensure a resource-owning generator is closed after early termination?

## Decorators

26. What is a decorator?
27. Why are functions called first-class objects in Python?
28. What is a closure, and how does it relate to decorators?
29. What is a wrapper function?
30. What is the purpose of `*args` and `**kwargs` in a decorator?
31. Why should a decorator preserve the wrapped function's return value?
32. What is the purpose of `functools.wraps`?
33. What information can be lost if `wraps` is not used?
34. How do you create a decorator that accepts arguments?
35. How are multiple decorators applied?
36. Does the order of decorators matter?
37. How can a decorator be used for logging?
38. How can a decorator be used for timing?
39. How do decorators work with methods?
40. Name common built-in decorators and explain their purpose.

## Context Managers

41. What is a context manager?
42. What problem does the `with` statement solve?
43. What are `__enter__()` and `__exit__()`?
44. What are the parameters received by `__exit__()`?
45. How can `__exit__()` suppress an exception?
46. Why should exceptions not be suppressed accidentally?
47. How do you create a context manager using a class?
48. How do you create a context manager using `@contextmanager`?
49. Why is `try`/`finally` commonly used with generator-based context managers?
50. What is the difference between `closing()` and a normal context manager?
51. What is the purpose of `ExitStack`?
52. When would `suppress()` be appropriate?
53. How does a context manager help with file handling?
54. Does the value after `as` have to be the context manager itself?

## Applied and Design Questions

55. When would you choose a generator instead of a list?
56. When would you choose a custom iterator class instead of a generator function?
57. How can you chain generator functions into a pipeline?
58. How can decorators separate cross-cutting behavior from business logic?
59. How can a context manager guarantee cleanup when an exception occurs?
60. How would you combine a generator, decorator, and context manager to analyze a large log file?

---

# 46. Quick Summary

- An **iterable** can provide an iterator; an **iterator** produces values one at a time.
- `iter()` obtains an iterator and `next()` requests its next value.
- The iterator protocol uses `__iter__()` and `__next__()`.
- `StopIteration` signals that an iterator is exhausted.
- A **generator** is an iterator commonly created with a function containing `yield` or a generator expression.
- `yield` produces a value and pauses execution while preserving local state.
- Generators use lazy evaluation and can reduce memory use for large streams of data.
- `yield from` delegates iteration to another iterable or generator.
- Generator objects support `send()`, `throw()`, and `close()` for advanced control.
- A **decorator** wraps a callable to add or modify behavior.
- Functions are first-class objects and can be passed around and returned.
- Use `*args` and `**kwargs` to forward flexible arguments through wrappers.
- Use `functools.wraps` to preserve useful metadata of the wrapped function.
- Decorator factories allow configuration, and decorator order can affect behavior.
- A **context manager** manages setup and cleanup around a `with` block.
- Class-based context managers implement `__enter__()` and `__exit__()`.
- `contextlib.contextmanager` creates a context manager from a generator function.
- `contextlib` also provides tools such as `closing`, `suppress`, `redirect_stdout`, and `ExitStack`.
- Use generators for lazy data processing, decorators for reusable behavior around callables, and context managers for reliable resource management.

