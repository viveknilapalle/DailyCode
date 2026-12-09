# Day 14 — Advanced Function Arguments

## 1. Introduction

In Day 13, you learned how to define functions, pass arguments, return values, and manage scope. Python provides additional features that make functions more flexible and reusable.

This lesson covers:

- `*args` for accepting a variable number of positional arguments.
- `**kwargs` for accepting a variable number of keyword arguments.
- Argument unpacking with `*` and `**`.
- Lambda expressions for small anonymous functions.
- Docstrings for documenting functions.
- Positional-only and keyword-only parameters.
- A practical reusable report-summary function.

---

## 2. Variable-Length Positional Arguments: `*args`

### 2.1 Why use `*args`?

Normally, a function accepts the number of arguments specified in its definition:

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

But what if the caller needs to pass two, three, five, or more numbers?

You could define separate functions or add many parameters. A more flexible solution is `*args`.

`*args` allows a function to accept any number of positional arguments.

### 2.2 Syntax

```python
def function_name(*args):
    # statements
    pass
```

- The `*` collects extra positional arguments.
- `args` is a conventional parameter name. You can use another valid name, but `args` is the standard convention.
- Inside the function, `args` is a tuple.
- If no extra positional arguments are supplied, it is an empty tuple.

### 2.3 Basic example

```python
def add_numbers(*args):
    total = 0

    for number in args:
        total += number

    return total


print(add_numbers(10, 20))
print(add_numbers(10, 20, 30))
print(add_numbers(5, 10, 15, 20, 25))
print(add_numbers())
```

Output:

```text
30
60
75
0
```

The function works with different numbers of arguments without changing its definition.

### 2.4 Understanding the collected tuple

```python
def show_values(*args):
    print(args)
    print(type(args))
    print(len(args))


show_values(10, 20, 30, 40)
```

Output:

```text
(10, 20, 30, 40)
<class 'tuple'>
4
```

### 2.5 Combining regular parameters and `*args`

Regular parameters can appear before `*args`.

```python
def calculate_total(customer, *prices):
    total = sum(prices)
    return f"{customer}'s total is {total}"


print(calculate_total("Amit", 100, 200, 300))
```

Here:
- `"Amit"` is assigned to `customer`.
- `100`, `200`, and `300` are collected into `prices`.

Output:

```text
Amit's total is 600
```

A regular positional parameter before `*args` must receive its required argument. Otherwise, Python raises a `TypeError`.

### 2.6 A parameter after `*args`

Parameters placed after `*args` must be supplied by keyword.

```python
def create_message(*items, separator):
    return separator.join(items)


print(create_message("Python", "Java", "C++", separator=" | "))
```

Output:

```text
Python | Java | C++
```

The `separator` parameter is keyword-only because it appears after `*args`.

This is useful when a parameter should be clearly identified at the call site.

---

## 3. Variable-Length Keyword Arguments: `**kwargs`

### 3.1 Why use `**kwargs`?

Sometimes a function needs to accept a flexible set of named values.

For example, a report function might receive:
- title
- author
- department
- date
- status

Different reports may contain different metadata. Defining a separate parameter for every possible field can make the function difficult to maintain.

`**kwargs` collects extra keyword arguments into a dictionary.

### 3.2 Syntax

```python
def function_name(**kwargs):
    # statements
    pass
```

- The `**` collects extra keyword arguments.
- `kwargs` is the conventional name.
- Inside the function, `kwargs` is a dictionary.
- If no extra keyword arguments are supplied, it is an empty dictionary.

### 3.3 Basic example

```python
def display_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_details(
    name="Vivek",
    age=21,
    course="Computer Science",
    city="Latur"
)
```

Possible output:

```text
name: Vivek
age: 21
course: Computer Science
city: Latur
```

The caller can provide different keyword names without changing the function definition.

### 3.4 Inspecting `kwargs`

```python
def show_details(**kwargs):
    print(kwargs)
    print(type(kwargs))
    print(kwargs.get("name", "Name not provided"))


show_details(name="Amit", age=22)
```

Output:

```text
{'name': 'Amit', 'age': 22}
<class 'dict'>
Amit
```

Useful dictionary operations include:
- `kwargs.keys()` — returns a view of the keys.
- `kwargs.values()` — returns a view of the values.
- `kwargs.items()` — returns a view of key-value pairs.
- `kwargs.get(key, default)` — retrieves a value, or the default if the key is absent.

### 3.5 Combining regular parameters, `*args`, and `**kwargs`

```python
def student_report(name, *marks, **details):
    print("Student:", name)
    print("Marks:", marks)
    print("Additional details:", details)


student_report(
    "Amit",
    85,
    90,
    78,
    department="Computer Science",
    year=3
)
```

Output:

```text
Student: Amit
Marks: (85, 90, 78)
Additional details: {'department': 'Computer Science', 'year': 3}
```

A common parameter order is:

```python
def function_name(required_parameter, *args, **kwargs):
    pass
```

More generally, Python's full parameter ordering rules allow positional-only parameters, ordinary parameters, `*args`, keyword-only parameters, and `**kwargs` in defined positions. The important practical rule is to keep the order valid and make the intended calling style clear.

### 3.6 `*args` vs `**kwargs`

| Feature | `*args` | `**kwargs` |
|---|---|---|
| Collects | Extra positional arguments | Extra keyword arguments |
| Data type inside function | Tuple | Dictionary |
| Call example | `func(10, 20)` | `func(name="Amit")` |
| Common use | Flexible number of values | Flexible named options |

---

## 4. Argument Unpacking

Argument unpacking is the reverse of argument collection.

- `*` unpacks an iterable into positional arguments.
- `**` unpacks a mapping, usually a dictionary, into keyword arguments.

### 4.1 Unpacking a list or tuple using `*`

Suppose a function expects three positional arguments:

```python
def calculate_total(a, b, c):
    return a + b + c


values = [10, 20, 30]

print(calculate_total(*values))
```

Output:

```text
60
```

The call is equivalent to:

```python
calculate_total(10, 20, 30)
```

The iterable must provide a compatible number of positional values for the function's parameters.

### 4.2 Unpacking a tuple

```python
def introduce(name, age, city):
    print(f"My name is {name}, I am {age}, and I live in {city}.")


details = ("Amit", 21, "Pune")

introduce(*details)
```

### 4.3 Unpacking a dictionary using `**`

```python
def student_details(name, age, course):
    print(name, age, course)


details = {
    "name": "Amit",
    "age": 21,
    "course": "Computer Science"
}

student_details(**details)
```

Output:

```text
Amit 21 Computer Science
```

The dictionary keys must match the function's keyword parameter names, unless the function accepts the unmatched names through `**kwargs`.

### 4.4 Combining unpacking

```python
def display_order(customer, *items, delivery="Standard"):
    print("Customer:", customer)
    print("Items:", items)
    print("Delivery:", delivery)


customer = "Amit"
items = ["Laptop", "Mouse", "Keyboard"]
options = {"delivery": "Express"}

display_order(customer, *items, **options)
```

Output:

```text
Customer: Amit
Items: ('Laptop', 'Mouse', 'Keyboard')
Delivery: Express
```

### 4.5 Unpacking when calling another function

A function can receive flexible arguments and pass them to another function.

```python
def add(a, b, c):
    return a + b + c


def calculate(*args):
    return add(*args)


print(calculate(10, 20, 30))
```

This technique is useful when writing wrappers, reusable utilities, and functions that delegate work to other functions.

### 4.6 Common unpacking errors

**Incorrect number of positional values**

```python
def display(a, b):
    print(a, b)


values = [10, 20, 30]
# display(*values)  # TypeError: too many positional arguments
```

**Unexpected keyword**

```python
def display(name):
    print(name)


details = {"username": "Amit"}
# display(**details)  # TypeError: unexpected keyword argument
```

**Duplicate argument values**

```python
def display(name):
    print(name)


# display("Amit", **{"name": "Rahul"})
# TypeError: multiple values for argument 'name'
```

Check the function signature and the contents of the iterable or dictionary before unpacking.

---

## 5. Lambda Expressions

### 5.1 What is a lambda expression?

A lambda expression creates a small anonymous function: a function without a regular `def` statement or a declared function name.

Lambda functions are generally used for short operations, especially when a function is needed temporarily as an argument to another function.

### 5.2 Syntax

```python
lambda parameters: expression
```

Important points:
- `lambda` is the keyword.
- Parameters work like regular function parameters.
- The expression is evaluated and its result is returned automatically.
- A lambda expression contains one expression, not a block of statements.
- You do not write an explicit `return` statement inside a lambda.

### 5.3 Basic example

Regular function:

```python
def square(number):
    return number ** 2


print(square(5))
```

Equivalent lambda:

```python
square = lambda number: number ** 2

print(square(5))
```

Output:

```text
25
```

Although assigning a lambda to a variable is possible, use `def` when a reusable function needs a meaningful name, documentation, or multiple statements.

### 5.4 Lambda with multiple parameters

```python
add = lambda a, b: a + b

print(add(10, 20))
```

Output:

```text
30
```

### 5.5 Lambda with conditional expressions

```python
check_number = lambda number: "Even" if number % 2 == 0 else "Odd"

print(check_number(10))
print(check_number(7))
```

Output:

```text
Even
Odd
```

The conditional expression is still a single expression, so it is valid in a lambda.

### 5.6 Lambda with `sorted()`

The `key` parameter of `sorted()` accepts a function that determines the sorting key.

```python
students = [
    ("Amit", 85),
    ("Rahul", 92),
    ("Neha", 78),
    ("Priya", 89)
]

result = sorted(students, key=lambda student: student[1])

print(result)
```

Output:

```text
[('Neha', 78), ('Amit', 85), ('Priya', 89), ('Rahul', 92)]
```

To sort by marks in descending order:

```python
result = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)
```

Here:
- `student` represents one tuple.
- `student[1]` selects the marks.
- `key` tells `sorted()` which value to compare.
- `reverse=True` sorts in descending order.

### 5.7 Lambda with `map()`

`map(function, iterable)` applies a function to each item in an iterable and returns a map iterator.

```python
numbers = [1, 2, 3, 4, 5]

squares = map(lambda number: number ** 2, numbers)

print(list(squares))
```

Output:

```text
[1, 4, 9, 16, 25]
```

Arguments:
- `function`: the operation to apply.
- `iterable`: the source iterable.

Return value: a lazy map iterator. Convert it to `list()` if you need to display or store all results immediately.

### 5.8 Lambda with `filter()`

`filter(function, iterable)` keeps items for which the function returns a truthy value.

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = filter(lambda number: number % 2 == 0, numbers)

print(list(even_numbers))
```

Output:

```text
[2, 4, 6, 8]
```

Arguments:
- `function`: a function that tests each item.
- `iterable`: the source iterable.

Return value: a lazy filter iterator.

### 5.9 When should you use lambda?

Use lambda when:
- The operation is short and easy to understand.
- A function is needed temporarily as a `key`, mapping function, or filtering condition.
- Defining a separate function would add unnecessary complexity.

Prefer `def` when:
- The operation needs multiple statements.
- The logic is complex.
- The function needs a descriptive name and docstring.
- The function will be reused in several places.

Avoid deeply nested or complicated lambda expressions because they are difficult to read and debug.

---

## 6. Docstrings

### 6.1 What is a docstring?

A docstring is a string literal used to document a module, class, or function.

It explains what the object does, what its parameters mean, and what it returns.

A docstring is written as the first statement inside the function, class, or module. Triple quotes are commonly used.

### 6.2 Basic function docstring

```python
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.

    Args:
        length: Length of the rectangle.
        width: Width of the rectangle.

    Returns:
        The calculated area.
    """
    return length * width
```

### 6.3 Accessing a docstring

Python stores a function's docstring in its `__doc__` attribute.

```python
print(calculate_area.__doc__)
```

You can also use:

```python
help(calculate_area)
```

`help()` displays documentation for the object.

### 6.4 A useful docstring structure

For a function with several parameters, document:

1. A short description of the function.
2. Arguments and their expected meaning.
3. Return value.
4. Important exceptions or assumptions, when relevant.

Example:

```python
def calculate_average(marks):
    """
    Calculate the average of a collection of marks.

    Args:
        marks: An iterable containing numeric marks.

    Returns:
        The arithmetic mean as a float.

    Raises:
        ValueError: If no marks are provided.
    """
    if not marks:
        raise ValueError("At least one mark is required")

    return sum(marks) / len(marks)
```

This example assumes `marks` is a collection that supports both iteration and `len()`. A generator, for example, does not support `len()` directly.

### 6.5 Docstring vs comment

| Docstring | Comment |
|---|---|
| Documents a module, class, or function | Explains code or reasoning |
| Written as the first statement in the documented object | Can appear wherever useful |
| Available through `__doc__` and `help()` | Not stored as object documentation |
| Explains purpose, parameters, return values, etc. | Often explains implementation details |

Example comment:

```python
# Start total at zero before adding each value.
total = 0
```

Example docstring:

```python
def sum_values(values):
    """Return the sum of the supplied numeric values."""
    return sum(values)
```

### 6.6 Good documentation practices

- Explain what a function does, not every obvious line.
- Document parameters and return values accurately.
- Mention important assumptions and exceptions.
- Update the docstring when the function's behavior changes.
- Use clear and consistent wording.

---

## 7. Positional-Only Parameters

### 7.1 Introduction

Python allows you to require certain parameters to be passed only by position.

The `/` symbol in a function definition marks the parameters before it as positional-only.

### 7.2 Syntax

```python
def function_name(parameter1, parameter2, /, parameter3):
    pass
```

- `parameter1` and `parameter2` are positional-only.
- `parameter3` can be passed positionally or by keyword.
- `/` is a separator, not a parameter.

### 7.3 Example

```python
def divide(a, b, /):
    return a / b


print(divide(10, 2))
```

Valid:

```python
divide(10, 2)
```

Invalid:

```python
# divide(a=10, b=2)
# TypeError: positional-only arguments passed as keyword arguments
```

### 7.4 Why use positional-only parameters?

They are useful when:
- The parameter names are implementation details.
- You want to prevent callers from depending on parameter names.
- You are designing an API where positional use is intentional.

For most beginner-defined application functions, ordinary parameters are sufficient. Learn the syntax and recognize it when reading Python APIs.

---

## 8. Keyword-Only Parameters

### 8.1 Introduction

A keyword-only parameter must be supplied using its parameter name.

A bare `*` in a function definition marks all following parameters as keyword-only.

### 8.2 Syntax

```python
def function_name(parameter1, *, parameter2):
    pass
```

- `parameter1` can be positional or keyword.
- `parameter2` must be supplied by keyword.

### 8.3 Example

```python
def create_user(name, *, role, active=True):
    print("Name:", name)
    print("Role:", role)
    print("Active:", active)


create_user("Amit", role="Admin")
```

Output:

```text
Name: Amit
Role: Admin
Active: True
```

Valid calls:

```python
create_user("Amit", role="Admin")
create_user(name="Amit", role="Admin")
create_user("Amit", role="Admin", active=False)
```

Invalid call:

```python
# create_user("Amit", "Admin")
# TypeError: role must be passed by keyword
```

### 8.4 Why use keyword-only parameters?

They improve readability when a function has optional settings or parameters with similar data types.

Compare:

```python
create_user("Amit", "Admin", False)
```

with:

```python
create_user("Amit", role="Admin", active=False)
```

The second call makes the meaning of each option clear.

### 8.5 Combining positional-only and keyword-only parameters

```python
def create_record(record_id, /, name, *, status="Pending"):
    print(record_id, name, status)


create_record(101, "Monthly Report", status="Completed")
```

Parameter categories:
- `record_id`: positional-only.
- `name`: positional-or-keyword.
- `status`: keyword-only.

---

## 9. Function Parameter Markers: Quick Reference

| Marker | Meaning |
|---|---|
| `*args` | Collect extra positional arguments into a tuple |
| `**kwargs` | Collect extra keyword arguments into a dictionary |
| `*` in a definition | Parameters after it are keyword-only |
| `/` in a definition | Parameters before it are positional-only |
| `*values` in a call | Unpack an iterable into positional arguments |
| `**details` in a call | Unpack a mapping into keyword arguments |

Remember that `*` and `**` have related but different roles depending on whether they appear in a function definition or a function call.

---

## 10. Practical Program — Reusable Report-Summary Function

### 10.1 Problem statement

Create a reusable function that accepts a report title, a collection of numeric values, and optional metadata. It should calculate and display a summary containing:

- Report title.
- Number of records.
- Total.
- Average.
- Minimum value.
- Maximum value.
- Optional metadata such as department, author, or reporting period.

The function should handle a variable number of numeric values and a flexible set of metadata fields.

### 10.2 Concepts to apply

| Requirement | Python concept |
|---|---|
| Accept a flexible number of values | `*args` |
| Accept optional named metadata | `**kwargs` |
| Pass a list or tuple of values | Argument unpacking with `*` |
| Pass metadata from a dictionary | Argument unpacking with `**` |
| Keep the function understandable | Docstrings |
| Make important options explicit | Keyword-only parameters |
| Format summary text | f-strings |

### 10.3 Suggested function design

Start with a function signature similar to:

```python
def generate_report(title, *values, **metadata):
    """Generate a summary for a numeric report."""
    pass
```

Inside the function, plan to:

1. Check whether numeric values were supplied.
2. Calculate the number of records.
3. Calculate the total using `sum()`.
4. Calculate the average.
5. Find the minimum and maximum values.
6. Print or return the report summary.
7. Display each metadata key-value pair.

Consider whether the function should return a formatted string rather than printing directly. Returning a string makes the function easier to reuse in a terminal, a file, a web application, or a test.

### 10.4 Example input

```python
sales = [1200, 1500, 1800, 1000, 2000]

metadata = {
    "department": "Sales",
    "author": "Amit",
    "period": "November 2026"
}
```

A possible call:

```python
report = generate_report(
    "Monthly Sales Report",
    *sales,
    **metadata
)

print(report)
```

### 10.5 Expected output format

Your output may follow this structure:

```text
================================
       MONTHLY SALES REPORT
================================
Records       : 5
Total         : 7500
Average       : 1500.00
Minimum       : 1000
Maximum       : 2000

Additional Information:
Department    : Sales
Author        : Amit
Period        : November 2026
================================
```

The exact formatting is up to you, provided all required information is included.

### 10.6 Additional improvements

After the basic version works, consider these extensions:

- Add a keyword-only parameter such as `currency` or `decimal_places`.
- Validate that every supplied value is numeric.
- Handle an empty collection without causing `min()` or `max()` errors.
- Return the report as a string.
- Add a docstring describing parameters, return value, and validation behavior.
- Use a lambda with `sorted()` to display the largest or smallest records if you extend the report to named records.

Do not try to implement every extension at once. Build the basic function first, then improve it incrementally.

---

## 11. Common Mistakes

### 11.1 Confusing `*args` with a list

```python
def display(*args):
    print(type(args))


display(10, 20, 30)
```

`args` is a tuple, not a list.

### 11.2 Confusing `**kwargs` with a tuple

```python
def display(**kwargs):
    print(type(kwargs))


display(name="Amit", age=21)
```

`kwargs` is a dictionary.

### 11.3 Forgetting to unpack a collection

```python
def add(a, b, c):
    return a + b + c


values = [10, 20, 30]

# add(values)    # Incorrect: one argument supplied
add(*values)     # Correct: three positional arguments
```

### 11.4 Using the wrong dictionary keys

```python
def introduce(name, age):
    print(name, age)


details = {"username": "Amit", "age": 21}

# introduce(**details)  # Incorrect: username is not a parameter
```

Rename the key or define a compatible parameter.

### 11.5 Writing multiple statements in a lambda

A lambda is intended for a single expression. Use `def` for multi-step logic.

### 11.6 Using positional arguments for keyword-only parameters

```python
def send_email(to, *, subject):
    pass


# send_email("a@example.com", "Hello")  # Incorrect
send_email("a@example.com", subject="Hello")
```

### 11.7 Passing keyword arguments to positional-only parameters

```python
def process(value, /):
    return value


# process(value=10)  # Incorrect
process(10)
```

### 11.8 Writing a docstring in the wrong location

A function docstring must be the first statement in the function body.

```python
def greet():
    """Return a greeting."""
    return "Hello"
```

A string written after another statement is not the function's docstring.

---

## 12. Best Practices

1. Use `*args` only when the function genuinely needs a variable number of positional values.
2. Use `**kwargs` when flexible named options are useful.
3. Choose meaningful parameter names when defining regular parameters.
4. Prefer keyword-only parameters for optional settings whose meaning should be explicit.
5. Use positional-only parameters when there is a clear API-design reason.
6. Use argument unpacking to pass existing collections and mappings cleanly.
7. Prefer `def` over a complex lambda expression.
8. Write docstrings for reusable functions.
9. Validate external input instead of assuming every caller supplies valid data.
10. Prefer returning results over printing inside reusable calculation functions.

---

## 13. Independent Practice Questions

Write your solutions in `practice.py`. These are questions only; implement them independently.

### A. `*args`

1. Write a function that accepts any number of integers and returns their sum.
2. Write a function that accepts any number of values and returns their average. Handle the case where no values are supplied.
3. Create a function that returns the largest number from the supplied positional arguments.
4. Write a function that counts how many supplied arguments are even.
5. Create a function that accepts a student's name followed by any number of marks and returns the total marks.
6. Write a function that accepts any number of strings and joins them with a separator.
7. Create a function that returns the product of all supplied numeric arguments.
8. Write a function that accepts a category and any number of product names, then returns a formatted category summary.

### B. `**kwargs`

9. Write a function that accepts any number of student details and displays each key-value pair.
10. Create a function that accepts a person's name and optional details such as age, city, and course.
11. Write a function that counts how many keyword values are numeric.
12. Create a function that accepts product information and returns a formatted product description.
13. Write a function that checks whether a required key exists in the supplied keyword arguments.
14. Create a function that accepts employee details and returns a dictionary containing them.
15. Write a function that accepts configuration options and displays only the options whose values are truthy.

### C. Argument unpacking

16. Create a list of three numbers and pass them to a function that accepts three parameters using `*`.
17. Create a dictionary of student details and pass it to a function using `**`.
18. Write a function that accepts a list of marks and delegates calculation to another function using unpacking.
19. Combine a positional argument, unpacked list, and unpacked dictionary in one function call.
20. Create a function that accepts `*args` and forwards them to another function.
21. Create a function that accepts `**kwargs` and forwards them to another function.
22. Given two lists, use unpacking to pass their elements to a function that accepts four parameters.

### D. Lambda expressions

23. Write a lambda expression to calculate the square of a number.
24. Write a lambda expression to check whether a number is positive, negative, or zero.
25. Use `sorted()` and a lambda to sort a list of tuples by the second element.
26. Use `map()` with a lambda to convert a list of temperatures from Celsius to Fahrenheit.
27. Use `filter()` with a lambda to extract numbers divisible by five.
28. Use a lambda to sort a list of names by their length.
29. Use `map()` to convert a list of strings to uppercase.
30. Use `filter()` to select words longer than five characters.

### E. Docstrings and parameter kinds

31. Write a function that calculates the area of a circle and document it with a docstring.
32. Create a function with two positional-only parameters.
33. Create a function with at least two keyword-only parameters.
34. Create a function that combines positional-only, positional-or-keyword, and keyword-only parameters.
35. Use `help()` to inspect the documentation of one of your functions.
36. Write a function with a docstring that documents its parameters, return value, and possible exception.

### F. Practical application

37. Build a reusable student result-summary function using `*args`.
38. Build an employee profile function using `**kwargs`.
39. Build a product invoice function that accepts variable product prices and keyword-only tax percentage.
40. Build a report-summary function that accepts a title, numeric values, and optional metadata.
41. Extend the report-summary function to return a formatted string instead of printing directly.
42. Add validation for empty input and non-numeric values to your report-summary function.

---

## 14. Interview and Revision Questions

1. What problem does `*args` solve?
2. What is the data type of `args` inside a function?
3. What problem does `**kwargs` solve?
4. What is the data type of `kwargs` inside a function?
5. Can a function use both `*args` and `**kwargs`?
6. What is the conventional parameter order when using regular parameters, `*args`, and `**kwargs`?
7. What is the difference between collecting arguments and unpacking arguments?
8. What does `*` do in a function call?
9. What does `**` do in a function call?
10. What happens if an unpacked list contains too many values for the function?
11. What happens if a dictionary contains a key that the function does not accept?
12. What is a lambda expression?
13. How is a lambda expression different from a function defined with `def`?
14. Why are lambda expressions commonly used with `sorted()`?
15. What does `map()` return?
16. What does `filter()` return?
17. What is a docstring?
18. How can you access a function's docstring?
19. What is the difference between a docstring and a comment?
20. What does `/` indicate in a function definition?
21. What does a bare `*` indicate in a function definition?
22. What is a positional-only parameter?
23. What is a keyword-only parameter?
24. Why can keyword-only parameters improve readability?
25. Can a function have both positional-only and keyword-only parameters?
26. When should you prefer a regular function over a lambda?
27. Why should reusable functions generally return values rather than only print them?
28. How would you design a function that accepts a flexible number of values and optional metadata?

---

## 15. Quick Summary

| Concept | Key point |
|---|---|
| `*args` | Collects extra positional arguments into a tuple |
| `**kwargs` | Collects extra keyword arguments into a dictionary |
| `*iterable` | Unpacks iterable items into positional arguments |
| `**mapping` | Unpacks mapping entries into keyword arguments |
| Lambda | Small anonymous function containing one expression |
| `map()` | Applies a function to each item and returns an iterator |
| `filter()` | Selects items based on a function and returns an iterator |
| Docstring | Documentation string for a module, class, or function |
| `/` | Marks preceding parameters as positional-only |
| Bare `*` | Marks following parameters as keyword-only |

The central idea of Day 14 is to make functions flexible without making them confusing. Use variable-length arguments when the number of inputs can change, unpacking when data is already stored in collections, lambda expressions for small operations, and clear parameter rules and docstrings to make reusable functions easier to understand.
