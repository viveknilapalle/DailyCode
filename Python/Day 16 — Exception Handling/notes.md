# Day 16 — Exception Handling

## 1. Introduction

Programs do not always run exactly as expected. A user may enter text when a number is required, a file may not exist, a calculation may be invalid, or a required resource may be unavailable.

These situations can cause **exceptions**. If an exception is not handled, Python normally stops the current execution path and displays a traceback.

Exception handling allows you to detect and respond to runtime problems in a controlled way.

This lesson covers:

- Errors and exceptions.
- Common built-in exceptions.
- `try` and `except`.
- Handling multiple exception types.
- `else` and `finally`.
- Raising exceptions with `raise`.
- Creating custom exceptions.
- Exception propagation and re-raising.
- Best practices for reliable error handling.

---

## 2. Errors and Exceptions

### 2.1 What is an error?

An error is a problem in a program that prevents it from working as intended. Errors can occur at different stages.

Common categories include:

1. **Syntax errors:** The code does not follow Python's grammar.
2. **Runtime errors:** A problem occurs while the program is running. Many runtime problems are represented by exceptions.
3. **Logical errors:** The program runs but produces an incorrect result because its logic is wrong.

### 2.2 Syntax errors

A syntax error occurs when Python cannot parse the code.

```python
if 10 > 5
    print("Ten is greater")
```

The colon is missing after the condition. Python reports a `SyntaxError`.

Syntax errors generally need to be corrected in the source code; they are not handled by an ordinary `try` block around code that cannot be parsed.

### 2.3 Runtime exceptions

An exception is an event raised during execution that interrupts the normal flow of a program.

```python
number = 10
result = number / 0

print(result)
```

This raises:

```text
ZeroDivisionError: division by zero
```

The statement after the division is not executed unless the exception is handled.

### 2.4 Logical errors

A logical error occurs when the program executes but the result is incorrect.

```python
length = 10
width = 5

area = length + width  # Incorrect formula
print(area)
```

The program runs, but the area of a rectangle should be calculated using multiplication.

Exception handling does not automatically detect logical mistakes. Correct program logic and testing are still necessary.

---

## 3. Common Built-in Exceptions

Python provides many built-in exception classes.

| Exception | When it commonly occurs |
|---|---|
| `ZeroDivisionError` | Dividing or taking a modulo by zero |
| `ValueError` | A value has the correct general type but is invalid for the operation |
| `TypeError` | An operation or function receives an inappropriate type |
| `NameError` | A name is not defined |
| `IndexError` | A sequence index is outside its valid range |
| `KeyError` | A dictionary key is not present |
| `AttributeError` | An object does not have the requested attribute |
| `FileNotFoundError` | A requested file or directory cannot be found |
| `ImportError` | An import operation fails |
| `ModuleNotFoundError` | A module cannot be found |
| `PermissionError` | An operation is not permitted by the operating system |
| `OverflowError` | A numeric operation produces a result too large for the operation |
| `RecursionError` | Maximum recursion depth is exceeded |
| `AssertionError` | An `assert` statement's condition is false |
| `StopIteration` | An iterator has no more items |

### 3.1 `ZeroDivisionError`

```python
a = 10
b = 0
print(a / b)
```

Division by zero raises `ZeroDivisionError`.

### 3.2 `ValueError`

```python
age = int("twenty")
```

The string cannot be converted to an integer, so Python raises `ValueError`.

### 3.3 `TypeError`

```python
result = "10" + 5
```

Python cannot add a string and an integer using this operation, so it raises `TypeError`.

### 3.4 `IndexError`

```python
numbers = [10, 20, 30]
print(numbers[5])
```

The requested index does not exist.

### 3.5 `KeyError`

```python
student = {"name": "Amit", "marks": 85}
print(student["age"])
```

The key `"age"` is missing.

### 3.6 `FileNotFoundError`

```python
with open("missing.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

If the file does not exist at the specified location, Python raises `FileNotFoundError`.

---

## 4. What Is Exception Handling?

Exception handling is the process of responding to exceptions so that a program can recover, display a useful message, or perform cleanup instead of terminating unexpectedly.

Python uses these main keywords:

- `try`
- `except`
- `else`
- `finally`
- `raise`

The basic structure is:

```python
try:
    # Code that may raise an exception
    pass

except SomeException:
    # Handle the exception
    pass
```

### 4.1 Basic `try` and `except`

```python
try:
    number = int(input("Enter a number: "))
    print("Number:", number)

except ValueError:
    print("Please enter a valid integer.")
```

If the user enters a valid integer, the `try` block completes.

If the user enters something that cannot be converted to an integer, Python raises `ValueError` and executes the matching `except` block.

### 4.2 Program flow

When Python executes a `try` block:

1. It begins executing the statements inside `try`.
2. If no exception occurs, the `except` blocks are skipped.
3. If an exception occurs, the remaining statements in that `try` block are skipped.
4. Python searches for a matching `except` block.
5. If a matching handler is found, it executes.
6. If no matching handler is found, the exception propagates to the caller.

```python
try:
    print("Step 1")
    number = int("abc")
    print("Step 2")

except ValueError:
    print("Invalid conversion")

print("Program continues")
```

Output:

```text
Step 1
Invalid conversion
Program continues
```

`Step 2` is not printed because the exception interrupted the `try` block.

---

## 5. Handling Specific Exceptions

It is usually better to catch the exception types you expect rather than catching every possible exception.

### 5.1 Handling `ValueError`

```python
try:
    age = int(input("Enter your age: "))
    print("Age:", age)

except ValueError:
    print("Age must be entered as a whole number.")
```

### 5.2 Handling `ZeroDivisionError`

```python
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("The second number cannot be zero.")
```

### 5.3 Handling multiple exception types

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except ValueError:
    print("Enter a valid integer.")

except ZeroDivisionError:
    print("Zero is not allowed.")
```

### 5.4 Handling multiple types in one `except`

You can group exception types in a tuple:

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except (ValueError, ZeroDivisionError):
    print("The input is invalid or the number is zero.")
```

Use separate handlers when the program needs to respond differently to each problem.

### 5.5 Capturing the exception object with `as`

The `as` keyword lets you access the exception object.

```python
try:
    number = int("abc")

except ValueError as error:
    print("Conversion failed:", error)
```

This can help with debugging or creating informative messages.

Be careful not to expose sensitive internal details to end users. A user-facing message can be simple while technical details are recorded separately in logs.

### 5.6 Exception handler ordering

When using multiple handlers, place more specific exception types before broader types.

```python
try:
    value = int("abc")

except ValueError:
    print("Invalid numeric value.")

except Exception:
    print("A different unexpected error occurred.")
```

`Exception` is broad and can match many ordinary application exceptions. If it appears first, later specific handlers may never be reached.

---

## 6. Catching Broad Exceptions

### 6.1 Using `except Exception`

```python
try:
    result = 10 / 0

except Exception as error:
    print("An error occurred:", error)
```

`Exception` is a base class for most built-in, non-system-exiting exceptions.

It can be useful at a boundary where an application needs to report or log an unexpected failure. However, catching it everywhere can hide programming mistakes.

### 6.2 Why bare `except` is risky

```python
try:
    result = 10 / 0

except:
    print("Something went wrong.")
```

A bare `except` can catch exceptions outside the normal `Exception` hierarchy, including signals used for program interruption.

Avoid bare `except` in ordinary application code.

Prefer:

```python
except Exception as error:
    ...
```

Or, even better, catch the specific exception types that you expect.

---

## 7. The `else` Block

The `else` block runs only when the `try` block completes without raising an exception.

```python
try:
    # Risky operation
    pass

except SomeException:
    # Handle an exception
    pass

else:
    # Runs only when try succeeds
    pass
```

Example:

```python
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid number.")

else:
    print("You entered:", number)
    print("Square:", number ** 2)
```

If conversion succeeds, the `else` block executes.

If conversion fails, the `except` block executes and `else` is skipped.

### 7.1 Why use `else`?

The `else` block separates code that should run after a successful operation from code that might raise the exception being handled.

This keeps the `try` block small and makes exception handling more precise.

---

## 8. The `finally` Block

The `finally` block runs whether the `try` block succeeds or an exception occurs. It is commonly used for cleanup operations.

```python
try:
    # Operation
    pass

except SomeException:
    # Handle exception
    pass

finally:
    # Cleanup
    pass
```

Example:

```python
try:
    number = int(input("Enter a number: "))
    print("Number:", number)

except ValueError:
    print("Invalid input.")

finally:
    print("Execution finished.")
```

The final message is displayed whether the input is valid or invalid.

### 8.1 `finally` with a file

```python
file = None

try:
    file = open("sample.txt", "r", encoding="utf-8")
    content = file.read()
    print(content)

except FileNotFoundError:
    print("File was not found.")

finally:
    if file is not None:
        file.close()
```

The `finally` block attempts to close the file even if reading fails after the file has been opened.

### 8.2 Prefer `with` for resource management

For files, a context manager is usually simpler and safer:

```python
try:
    with open("sample.txt", "r", encoding="utf-8") as file:
        content = file.read()

except FileNotFoundError:
    print("File was not found.")
```

The `with` statement manages the file's cleanup automatically.

### 8.3 `try`, `except`, `else`, and `finally` together

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Enter a valid integer.")

except ZeroDivisionError:
    print("Number cannot be zero.")

else:
    print("Result:", result)

finally:
    print("Calculation attempt completed.")
```

| Block | When it executes |
|---|---|
| `try` | Always begins first |
| `except` | When a matching exception occurs |
| `else` | When the `try` block completes without an exception |
| `finally` | During normal completion or exception handling, before control leaves the construct |

---

## 9. Raising Exceptions with `raise`

Sometimes a function detects invalid input and should report the problem to its caller.

The `raise` keyword allows you to raise an exception explicitly.

### 9.1 Basic syntax

```python
raise ExceptionType("Error message")
```

Example:

```python
age = -5

if age < 0:
    raise ValueError("Age cannot be negative")
```

### 9.2 Raising an exception inside a function

```python
def calculate_square_root(number):
    if number < 0:
        raise ValueError("Number cannot be negative")

    return number ** 0.5


print(calculate_square_root(25))
```

Calling the function with a negative number raises a `ValueError`.

### 9.3 Handle a raised exception at the caller

```python
def calculate_square_root(number):
    if number < 0:
        raise ValueError("Number cannot be negative")

    return number ** 0.5


try:
    result = calculate_square_root(-9)
    print(result)

except ValueError as error:
    print("Calculation error:", error)
```

The function detects invalid input and raises an exception. The caller decides how to respond.

### 9.4 Re-raising an exception

Inside an `except` block, a bare `raise` re-raises the currently handled exception.

```python
try:
    number = int("abc")

except ValueError:
    print("Logging the conversion failure.")
    raise
```

The exception is not swallowed. It continues propagating after the message is printed.

---

## 10. Custom Exceptions

Python provides many built-in exceptions, but sometimes an application needs exception types that describe its own rules.

You can create a custom exception by defining a class that inherits from `Exception`.

### 10.1 Basic custom exception

```python
class InvalidAgeError(Exception):
    """Raised when an age is outside the allowed range."""
    pass
```

Use it:

```python
def register_user(age):
    if age < 0:
        raise InvalidAgeError("Age cannot be negative")

    print("Registration successful")


try:
    register_user(-5)

except InvalidAgeError as error:
    print("Registration error:", error)
```

### 10.2 Custom exception with additional information

```python
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount

        message = (
            f"Insufficient balance: available {balance}, "
            f"requested {amount}"
        )

        super().__init__(message)
```

Use it:

```python
def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)

    return balance - amount


try:
    remaining = withdraw(1000, 1500)
    print("Remaining balance:", remaining)

except InsufficientBalanceError as error:
    print(error)
    print("Available:", error.balance)
    print("Requested:", error.amount)
```

### 10.3 When should you create custom exceptions?

Use custom exceptions when:
- An application has domain-specific rules.
- A built-in exception does not clearly describe the problem.
- Callers need to handle one particular category of application error.
- You want a clear exception hierarchy for a larger project.

Do not create a custom exception for every small validation condition. Built-in exceptions such as `ValueError` and `TypeError` are often sufficient.

---

## 11. Exception Hierarchy

Python exceptions are organized into an inheritance hierarchy.

A simplified view:

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   ├── OverflowError
    │   └── FloatingPointError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── ValueError
    ├── TypeError
    ├── NameError
    ├── OSError
    │   ├── FileNotFoundError
    │   └── PermissionError
    └── ImportError
        └── ModuleNotFoundError
```

This is a simplified illustration, not the complete hierarchy.

### 11.1 Why does the hierarchy matter?

Because exceptions inherit from other exception classes, a handler for a parent class can also catch instances of its child classes.

```python
try:
    number = 10 / 0

except ArithmeticError:
    print("An arithmetic error occurred.")
```

`ZeroDivisionError` is a subclass of `ArithmeticError`, so the handler matches it.

### 11.2 `BaseException` vs `Exception`

- `BaseException` is the root of Python's built-in exception hierarchy.
- `Exception` is the usual base class for application errors.
- `KeyboardInterrupt`, `SystemExit`, and `GeneratorExit` are direct subclasses of `BaseException`, not ordinary subclasses of `Exception`.

For normal application error handling, catch `Exception` or a more specific subclass rather than `BaseException`.

---

## 12. Exception Propagation

Exception propagation means that an exception moves up through the sequence of function calls until a matching handler is found.

```python
def divide(a, b):
    return a / b


def calculate():
    return divide(10, 0)


def main():
    try:
        result = calculate()
        print(result)

    except ZeroDivisionError:
        print("Cannot divide by zero.")


main()
```

The flow is:

1. `main()` calls `calculate()`.
2. `calculate()` calls `divide()`.
3. `divide()` raises `ZeroDivisionError`.
4. `calculate()` does not handle it, so it propagates to `main()`.
5. `main()` catches the exception.

### 12.1 Why is propagation useful?

A low-level function does not always know how the application should respond to a failure.

For example:
- A calculation function can raise `ValueError`.
- A command-line application can display an error message.
- A web application can return an appropriate response.
- A test can verify that the exception is raised.

Handling an exception at the correct level keeps functions reusable.

---

## 13. Exception Chaining

Sometimes one exception occurs while handling another exception. Python supports exception chaining to preserve the original cause.

### 13.1 Implicit exception context

If an exception occurs inside an `except` block, Python normally records the earlier exception as its context.

### 13.2 Explicit chaining with `raise ... from ...`

Use `from` to state that a new exception was caused by another exception.

```python
def read_age(value):
    try:
        return int(value)

    except ValueError as error:
        raise ValueError("Age must be a valid integer") from error
```

The new exception communicates the application-level problem while retaining the original conversion error as its cause.

### 13.3 Suppressing exception context

Python also supports:

```python
raise RuntimeError("Operation failed") from None
```

This suppresses the display of the previous exception context in the traceback. Use it only when hiding that context is intentional.

---

## 14. Assertions vs Exceptions

An `assert` statement checks a condition that should be true during program execution.

Syntax:

```python
assert condition, "Optional message"
```

Example:

```python
age = 20
assert age >= 0, "Age cannot be negative"
```

If the condition is false, Python raises `AssertionError`.

### 14.1 When to use assertions?

Assertions are useful for:
- Internal assumptions.
- Debugging.
- Checking conditions that should never be false if the program is correct.

### 14.2 When not to use assertions?

Do not use assertions as the only validation for user input or external data. Python can be run with optimization options that disable assertion statements.

For required input validation, use ordinary conditions and raise an appropriate exception:

```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")

    return age
```

---

## 15. Practical Examples

### 15.1 Safe integer input

```python
def get_integer():
    try:
        value = int(input("Enter an integer: "))
        return value

    except ValueError:
        print("Invalid input. Please enter an integer.")
        return None


number = get_integer()

if number is not None:
    print("You entered:", number)
```

### 15.2 Safe division function

```python
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Denominator cannot be zero")

    return a / b


try:
    result = divide(10, 2)
    print("Result:", result)

except ZeroDivisionError as error:
    print(error)
```

### 15.3 Dictionary lookup

```python
student = {
    "name": "Amit",
    "marks": 85
}

try:
    age = student["age"]

except KeyError:
    print("Age information is not available.")
```

If a missing key is an ordinary possibility rather than an exceptional condition, `student.get("age")` may be a simpler alternative.

### 15.4 File reading

```python
try:
    with open("notes.txt", "r", encoding="utf-8") as file:
        content = file.read()

except FileNotFoundError:
    print("The requested file does not exist.")

else:
    print(content)
```

### 15.5 Retry invalid input

```python
while True:
    try:
        age = int(input("Enter your age: "))

        if age < 0:
            raise ValueError("Age cannot be negative")

        break

    except ValueError as error:
        print("Invalid age:", error)

print("Accepted age:", age)
```

This keeps asking until a valid non-negative integer is entered.

---

## 16. Practical Application — Robust Calculator

Build a calculator that handles invalid input and calculation errors.

### 16.1 Requirements

Your calculator should:

- Accept two numeric inputs.
- Support addition, subtraction, multiplication, division, and modulus.
- Handle non-numeric input.
- Prevent division or modulus by zero.
- Handle invalid operation choices.
- Continue running until the user exits.
- Keep calculation functions reusable.

### 16.2 Suggested function design

```python
def get_number(prompt):
    """Read and return a valid numeric input."""
    pass


def add(a, b):
    """Return the sum of two numbers."""
    pass


def subtract(a, b):
    """Return the difference between two numbers."""
    pass


def multiply(a, b):
    """Return the product of two numbers."""
    pass


def divide(a, b):
    """Return the quotient, or raise an appropriate exception."""
    pass


def modulus(a, b):
    """Return the remainder, or raise an appropriate exception."""
    pass


def main():
    """Run the calculator application."""
    pass
```

These are suggested function signatures. You should implement the validation and error-handling behavior.

### 16.3 Suggested flow

1. Display the menu.
2. Ask for an operation.
3. Check whether the user wants to exit.
4. Validate the operation choice.
5. Read the two numbers safely.
6. Perform the selected calculation.
7. Catch expected calculation errors.
8. Display the result or a useful error message.
9. Return to the menu.

### 16.4 Design considerations

- Catch `ValueError` around numeric conversion.
- Catch expected calculation exceptions at the application boundary.
- Keep calculation functions free from input and print statements.
- Use `raise` when a calculation function receives invalid arguments.
- Use `finally` only if there is a cleanup action that genuinely needs to happen.
- Avoid a broad `except` that silently hides programming mistakes.

---

## 17. Common Mistakes

### 17.1 Catching every exception unnecessarily

Avoid:

```python
try:
    result = 10 / 0

except:
    pass
```

This hides the error and makes debugging difficult.

Prefer a specific handler:

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero.")
```

### 17.2 Using an incorrect exception type

```python
try:
    number = int("hello")

except ZeroDivisionError:
    print("Invalid input.")
```

The exception is `ValueError`, not `ZeroDivisionError`, so this handler does not match.

### 17.3 Putting too much code inside `try`

Avoid placing unrelated code in the same `try` block. A smaller `try` block makes it clearer which operation is expected to raise the handled exception.

### 17.4 Swallowing exceptions

Avoid silently ignoring errors:

```python
try:
    process_data()

except Exception:
    pass
```

If an error cannot be recovered from, report or propagate it appropriately.

### 17.5 Returning from `finally`

Avoid using `return` inside `finally` in ordinary application code. It can override a return value or suppress an exception raised earlier in the `try` or `except` block.

### 17.6 Using `assert` for user input validation

Use `if` and `raise` for required validation. Assertions are intended for internal assumptions and debugging.

### 17.7 Catching `BaseException`

Avoid catching `BaseException` for normal application error handling because it can intercept program-exit and keyboard-interruption signals.

### 17.8 Losing the original exception

When translating one exception into another, consider using exception chaining:

```python
raise RuntimeError("Could not process the record") from error
```

This preserves the original cause.

---

## 18. Best Practices

1. Catch only exceptions that you can handle meaningfully.
2. Prefer specific exception types over broad handlers.
3. Keep `try` blocks as small as practical.
4. Use `else` for code that should run only after successful execution.
5. Use `finally` or context managers for cleanup.
6. Use `raise` to report invalid conditions from reusable functions.
7. Handle exceptions at the level that knows how to respond.
8. Create custom exceptions when application-specific error types improve clarity.
9. Do not silently swallow unexpected exceptions.
10. Do not use assertions as a replacement for user-input validation.
11. Preserve the original cause when translating exceptions.
12. Write useful error messages without exposing sensitive internal information.
13. Test both successful and failing cases.
14. Avoid using exceptions for ordinary control flow when a simple condition is clearer.

---

## 19. Independent Practice Questions

Write your solutions in `practice.py`. These are questions only; implement them independently.

### A. Understanding exceptions

1. Write a program that intentionally raises `ZeroDivisionError`.
2. Write a program that causes `ValueError` during integer conversion.
3. Create a list and handle an invalid index using `IndexError`.
4. Create a dictionary and handle a missing key using `KeyError`.
5. Try to open a file that does not exist and handle `FileNotFoundError`.
6. Write a program that demonstrates the difference between a syntax error and a runtime exception. Keep the syntax-error example separate so it does not prevent the rest of the file from running.
7. Demonstrate a `TypeError` and explain why it occurs.
8. Create a program that produces a logical error without raising an exception.

### B. `try` and `except`

9. Ask the user for an integer and handle invalid input.
10. Ask for two numbers and handle division by zero.
11. Write a program with separate handlers for `ValueError` and `ZeroDivisionError`.
12. Handle `IndexError` while accessing a list.
13. Handle `KeyError` while accessing a dictionary.
14. Write a program that catches two exception types using one `except` clause.
15. Capture an exception object using `as` and display its message.
16. Create a program with specific exception handlers followed by a general `Exception` handler.

### C. `else` and `finally`

17. Write a program that uses `else` after successful numeric conversion.
18. Write a program that uses `finally` to display a completion message.
19. Combine `try`, multiple `except` blocks, `else`, and `finally`.
20. Read a file and ensure that it is closed even when reading fails.
21. Rewrite the file-reading program using a `with` statement.
22. Create a program that performs a calculation in `try` and displays the result only in `else`.

### D. Raising exceptions

23. Write a function that raises `ValueError` if a number is negative.
24. Write a function that raises an exception when a denominator is zero.
25. Create a function that validates a user's age.
26. Write a function that validates a password length and raises `ValueError` if it is too short.
27. Raise an exception from a function and handle it in the calling function.
28. Write a program that logs an error message and re-raises the original exception.
29. Create a function that validates a list of marks and rejects values outside the allowed range.

### E. Custom exceptions and propagation

30. Create a custom exception named `InvalidAgeError`.
31. Create a custom exception named `InsufficientBalanceError`.
32. Add additional information to a custom exception class.
33. Write three nested function calls and handle an exception in the outermost function.
34. Demonstrate how an exception propagates when an intermediate function does not handle it.
35. Translate a low-level exception into a custom application exception using `raise ... from ...`.
36. Demonstrate the difference between catching `Exception` and catching a specific exception.

### F. Practical application

37. Build a safe integer-input function that keeps asking until valid input is provided.
38. Build a division calculator with appropriate exception handling.
39. Build a file reader that handles missing files and invalid permissions.
40. Build a student marks program that validates input and handles invalid values.
41. Build a bank withdrawal function with a custom insufficient-balance exception.
42. Improve your Day 15 modular calculator by adding validation and exception handling.
43. Create a report-summary function that rejects empty or invalid numeric data with meaningful exceptions.
44. Write tests or test cases for both successful and failing inputs in one of your programs.

---

## 20. Interview and Revision Questions

1. What is an exception in Python?
2. What is the difference between a syntax error and a runtime exception?
3. What is a logical error?
4. Why is exception handling important?
5. What is the purpose of the `try` block?
6. What is the purpose of the `except` block?
7. Can a `try` block have multiple `except` blocks?
8. How do you handle multiple exception types in one handler?
9. What does `as` do in an exception handler?
10. Why should specific exceptions be caught before general exceptions?
11. What is the purpose of `else` in exception handling?
12. When does `finally` execute?
13. What is the difference between `else` and `finally`?
14. What does the `raise` keyword do?
15. How can you re-raise the current exception?
16. What is a custom exception?
17. How do you define a custom exception class?
18. Why should custom exceptions inherit from `Exception`?
19. What is exception propagation?
20. What happens when an exception is not handled in the current function?
21. What is the difference between `BaseException` and `Exception`?
22. Why is a bare `except` generally discouraged?
23. What is exception chaining?
24. What does `raise ... from ...` do?
25. What is the purpose of an assertion?
26. Why should assertions not be used for required user-input validation?
27. How does a context manager help with resource cleanup?
28. Where should exception handling be placed in a multi-module application?
29. How can you avoid hiding programming errors while handling expected failures?
30. How would you make a calculator robust against invalid input and calculation errors?

---

## 21. Quick Summary

| Concept | Key point |
|---|---|
| Exception | An event that interrupts normal program execution |
| `try` | Contains code that may raise an exception |
| `except` | Handles a matching exception |
| Multiple handlers | Handle different exception types separately |
| `as` | Binds the exception object to a variable |
| `else` | Runs when the `try` block completes without an exception |
| `finally` | Runs during normal completion or exception handling |
| `raise` | Explicitly raises an exception |
| Re-raise | Bare `raise` inside a handler propagates the current exception again |
| Custom exception | Application-specific exception class |
| Propagation | An exception moves up the call stack until handled |
| Exception chaining | Preserves the relationship between a new exception and its cause |
| `assert` | Checks an internal condition and raises `AssertionError` if false |

The central idea of Day 16 is to make programs respond to failures deliberately. Catch expected exceptions, validate input, raise meaningful errors from reusable functions, and handle failures at the level that knows what action to take.
