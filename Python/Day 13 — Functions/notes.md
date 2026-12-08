# Day 13 — Functions

## 1. Introduction to Functions

A **function** is a reusable block of code designed to perform a particular task. Instead of writing the same instructions repeatedly, you can place them inside a function and call that function whenever needed.

Functions help you:
- Reuse code.
- Divide a large program into smaller parts.
- Improve readability and organization.
- Reduce repeated code.
- Test and debug individual operations more easily.
- Separate a program's logic into meaningful tasks.

```python
def calculate_area(length, width):
    area = length * width
    return area

result = calculate_area(10, 5)
print(result)
```

Output: `50`

---

## 2. Defining a Function

Use the `def` keyword to define a function.

### Syntax

```python
def function_name(parameters):
    # Function body
    statements
    return value
```

### Parts of a function definition

- `def`: Keyword used to define a function.
- `function_name`: Name used to identify and call the function.
- `parameters`: Optional names that receive values when the function is called.
- `:`: Marks the beginning of the function body.
- Indented statements: Code executed when the function is called.
- `return`: Optional statement used to send a result back to the caller.

### Example

```python
def greet():
    print("Hello, welcome to Python!")

greet()
```

Output:

```text
Hello, welcome to Python!
```

Defining a function does not execute its body. The body runs only when the function is called.

```python
def greet():
    print("Hello!")

print("Function defined")
greet()
```

Output:

```text
Function defined
Hello!
```

In a normal script, a function must be defined before the call is executed. Calling a function before its definition has executed results in `NameError`.

---

## 3. Calling a Function

A function call tells Python to execute the function's body.

### Syntax

```python
function_name(arguments)
```

Example:

```python
def display_message():
    print("Learning Python functions")

display_message()
display_message()
```

Output:

```text
Learning Python functions
Learning Python functions
```

The same function can be called multiple times.

### Function execution flow

```python
def first():
    print("First function")

def second():
    print("Second function")

first()
second()
```

Output:

```text
First function
Second function
```

Python executes statements in order. When it encounters a function call, it executes that function and then continues with the next statement after the call.

---

## 4. Parameters and Arguments

Parameters and arguments are related, but they refer to different parts of a function call.

### 4.1 Parameters

A **parameter** is a variable listed in a function definition. It receives a value when the function is called.

```python
def greet(name):
    print("Hello", name)
```

Here, `name` is a parameter.

### 4.2 Arguments

An **argument** is the actual value or expression supplied when calling a function.

```python
greet("Amit")
```

Here, `"Amit"` is an argument.

| Term | Meaning | Example |
|---|---|---|
| Parameter | Name in the function definition | `name` in `def greet(name):` |
| Argument | Value supplied in a call | `"Amit"` in `greet("Amit")` |

### 4.3 Function with multiple parameters

```python
def add(a, b):
    result = a + b
    print(result)

add(10, 20)
```

Output: `30`

### 4.4 Passing expressions as arguments

Arguments can be literal values, variables, or expressions.

```python
def multiply(a, b):
    return a * b

x = 10
y = 5

result = multiply(x + 2, y * 2)
print(result)
```

Output: `120`

Python evaluates the argument expressions and passes their resulting values to the function.

---

## 5. Return Values

A function can send a result back to the code that called it. The `return` statement is used for this purpose.

### Syntax

```python
def function_name():
    return value
```

### Example

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

Output: `30`

The expression `a + b` is evaluated, and its result is returned to the caller.

### 5.1 Using a returned value in another expression

```python
def square(number):
    return number ** 2

result = square(5) + square(3)
print(result)
```

Output: `34`

### 5.2 Returning multiple values

Python functions can return multiple values separated by commas. Python packages them into a tuple.

```python
def calculate(a, b):
    total = a + b
    difference = a - b
    product = a * b

    return total, difference, product

result = calculate(10, 5)
print(result)
```

Output:

```text
(15, 5, 50)
```

You can unpack the returned tuple:

```python
total, difference, product = calculate(10, 5)

print(total)
print(difference)
print(product)
```

### 5.3 Returning a list or dictionary

A function can return any Python object, including collections.

```python
def get_student():
    return {
        "name": "Neha",
        "marks": 92
    }

student = get_student()
print(student["name"])
```

Output: `Neha`

### 5.4 `return` ends the function

When Python executes a `return` statement, the current function call ends immediately.

```python
def check_number(number):
    if number < 0:
        return "Negative number"

    return "Zero or positive number"

print(check_number(-5))
print(check_number(10))
```

Output:

```text
Negative number
Zero or positive number
```

Statements after an executed `return` are not reached.

### 5.5 A function without an explicit `return`

If a function reaches the end of its body without executing a `return` statement, Python returns `None`.

```python
def greet():
    print("Hello")

result = greet()
print(result)
```

Output:

```text
Hello
None
```

The `print()` function displays text, but it does not automatically return that displayed text.

### 5.6 `return` vs `print()`

| `print()` | `return` |
|---|---|
| Displays information on the output stream | Sends a value back to the caller |
| Does not return the displayed value | Makes the returned value available for further use |
| Useful for messages and debugging | Useful for calculations and reusable logic |

Using `print()`:

```python
def add(a, b):
    print(a + b)

result = add(10, 20)
print("Result variable:", result)
```

Output:

```text
30
Result variable: None
```

Using `return`:

```python
def add(a, b):
    return a + b

result = add(10, 20)
print("Result variable:", result)
```

Output:

```text
Result variable: 30
```

Prefer returning results from calculation functions so callers can decide what to do with them.

---

## 6. Positional Arguments

A positional argument is matched to a parameter based on its position in the function call.

```python
def introduce(name, age, city):
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

introduce("Amit", 21, "Pune")
```

Output:

```text
Name: Amit
Age: 21
City: Pune
```

The matching is:
- First argument `"Amit"` → `name`.
- Second argument `21` → `age`.
- Third argument `"Pune"` → `city`.

### Order matters

```python
def subtract(a, b):
    return a - b

print(subtract(10, 5))
print(subtract(5, 10))
```

Output:

```text
5
-5
```

Changing the argument order changes the result.

### Too few or too many positional arguments

```python
def add(a, b):
    return a + b

add(10)
```

This raises `TypeError` because the required argument `b` is missing.

```python
add(10, 20, 30)
```

This also raises `TypeError` because the function accepts only two positional arguments.

---

## 7. Keyword Arguments

A keyword argument supplies a value by explicitly specifying the parameter name.

### Syntax

```python
function_name(parameter_name=value)
```

### Example

```python
def introduce(name, age, city):
    print(name, age, city)

introduce(name="Neha", age=22, city="Mumbai")
```

Output: `Neha 22 Mumbai`

### 7.1 Keyword arguments can be supplied in a different order

```python
def introduce(name, age, city):
    print(name, age, city)

introduce(city="Pune", name="Amit", age=21)
```

Output: `Amit 21 Pune`

Python matches the values using parameter names rather than their positions.

### 7.2 Mixing positional and keyword arguments

Positional arguments can be followed by keyword arguments.

```python
def calculate_total(price, quantity, discount):
    return price * quantity - discount

result = calculate_total(100, 3, discount=20)
print(result)
```

Output: `280`

A positional argument cannot follow a keyword argument in a normal function call.

Incorrect:

```python
calculate_total(price=100, 3, discount=20)
```

Correct:

```python
calculate_total(100, 3, discount=20)
```

### 7.3 Duplicate argument values

Do not supply the same parameter both positionally and by keyword.

```python
def greet(name, age):
    print(name, age)

greet("Amit", name="Neha", age=21)
```

This raises `TypeError` because `name` receives two values.

---

## 8. Default Arguments

A default argument is a parameter that has a predefined value in the function definition. If the caller omits that argument, Python uses the default.

### Syntax

```python
def function_name(parameter=default_value):
    statements
```

### Example

```python
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Amit")
```

Output:

```text
Hello Guest
Hello Amit
```

### 8.1 Multiple default arguments

```python
def create_profile(name, age=18, city="Unknown"):
    print(name, age, city)

create_profile("Amit")
create_profile("Neha", 22)
create_profile("Rahul", 25, "Pune")
```

Output:

```text
Amit 18 Unknown
Neha 22 Unknown
Rahul 25 Pune
```

### 8.2 Required parameters must come before default parameters

Correct:

```python
def calculate(price, quantity=1):
    return price * quantity
```

Incorrect:

```python
def calculate(quantity=1, price):
    return price * quantity
```

Python raises `SyntaxError` because a non-default parameter follows a default parameter.

### 8.3 Overriding default values with keyword arguments

```python
def order_item(item, quantity=1, price=100):
    return quantity * price

print(order_item("Pen"))
print(order_item("Notebook", quantity=3))
print(order_item("Book", quantity=2, price=250))
```

Output:

```text
100
300
500
```

### 8.4 Important warning: Mutable default arguments

Avoid using a mutable object such as a list or dictionary as a default argument when you expect a fresh object on every function call.

Problematic example:

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("Pen"))
print(add_item("Book"))
print(add_item("Pencil"))
```

Output:

```text
['Pen']
['Pen', 'Book']
['Pen', 'Book', 'Pencil']
```

Default argument expressions are evaluated once when the function is defined, not every time the function is called. The same list is reused across calls.

### Correct approach: Use `None`

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items

print(add_item("Pen"))
print(add_item("Book"))
print(add_item("Pencil"))
```

Output:

```text
['Pen']
['Book']
['Pencil']
```

A new list is created for each call that does not supply an `items` argument. If the caller explicitly supplies a list, the function appends to that supplied list.

---

## 9. Positional, Keyword and Default Arguments Compared

| Argument style | How the value is supplied | Example |
|---|---|---|
| Positional | Based on parameter order | `greet("Amit", 21)` |
| Keyword | By parameter name | `greet(name="Amit", age=21)` |
| Default | Uses a predefined value when omitted | `greet("Amit")` when `age=18` |

These styles can be combined when the function definition allows them.

```python
def book_ticket(name, destination, seats=1):
    print(name, destination, seats)

book_ticket("Amit", "Pune")
book_ticket("Neha", "Mumbai", seats=2)
```

---

## 10. Variable Scope

**Scope** describes where a variable name can be accessed in a program.

Python uses scope rules to determine which variable a name refers to. Four important scope categories are:

- Local scope.
- Enclosing function scope.
- Global scope.
- Built-in scope.

These are commonly remembered using the **LEGB** lookup order: Local, Enclosing, Global, Built-in.

### 10.1 Local scope

A variable created inside a function is generally local to that function.

```python
def greet():
    message = "Hello from function"
    print(message)

greet()
```

Output: `Hello from function`

Trying to access `message` outside the function causes `NameError`:

```python
def greet():
    message = "Hello"

greet()
print(message)
```

The name `message` is local to `greet()`.

### 10.2 Global scope

A variable defined at the top level of a module has global scope within that module.

```python
message = "Hello from global scope"

def greet():
    print(message)

greet()
print(message)
```

Output:

```text
Hello from global scope
Hello from global scope
```

The function can read the global variable because there is no local variable with the same name.

### 10.3 Local variable with the same name as a global variable

```python
message = "Global message"

def display():
    message = "Local message"
    print(message)

display()
print(message)
```

Output:

```text
Local message
Global message
```

The local variable does not change the global variable.

### 10.4 The `global` keyword

Use `global` when a function needs to assign to a name at the module's global scope.

```python
count = 0

def increase():
    global count
    count += 1

increase()
increase()

print(count)
```

Output: `2`

Without `global`, an assignment to `count` inside the function makes it a local name. Reading it before assigning a local value can raise `UnboundLocalError`.

Use global variables carefully. Passing values through function parameters and returning results often makes code easier to test and maintain.

### 10.5 Enclosing scope and nested functions

A function defined inside another function is called a nested function. The inner function can access names from its enclosing function.

```python
def outer():
    message = "From outer function"

    def inner():
        print(message)

    inner()

outer()
```

Output: `From outer function`

Here, `message` belongs to the local scope of `outer()`. `inner()` can access it through the enclosing scope.

### 10.6 The `nonlocal` keyword

Use `nonlocal` when a nested function needs to reassign a variable from its nearest enclosing function scope, excluding the global scope.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    inner()

    print(count)

outer()
```

Output: `2`

Without `nonlocal`, assigning to `count` inside `inner()` would create a local variable in `inner()`.

### 10.7 Built-in scope

Python provides built-in names such as `len`, `sum`, `print`, `range`, `str`, and `int`.

```python
numbers = [10, 20, 30]

print(len(numbers))
print(sum(numbers))
```

Avoid naming your own variables or functions after commonly used built-ins, because doing so can hide the built-in name in that scope.

Avoid:

```python
list = [1, 2, 3]
```

Prefer:

```python
numbers = [1, 2, 3]
```

### 10.8 LEGB lookup order

When Python looks up a name inside a function, it follows this order:

1. **Local:** The current function.
2. **Enclosing:** Any enclosing function scopes, moving outward.
3. **Global:** The module's global scope.
4. **Built-in:** Python's built-in namespace.

```python
name = "Global"

def outer():
    name = "Enclosing"

    def inner():
        name = "Local"
        print(name)

    inner()

outer()
```

Output: `Local`

The local value is found first, so the other values are not used.

---

## 11. Functions and Mutable Arguments

When an object is passed to a function, the function receives a reference to that object. If the object is mutable, the function can modify it.

```python
def add_mark(marks, new_mark):
    marks.append(new_mark)

student_marks = [75, 80, 90]
add_mark(student_marks, 95)

print(student_marks)
```

Output: `[75, 80, 90, 95]`

The function modifies the same list object supplied by the caller.

### Rebinding a parameter is different

```python
def replace_marks(marks):
    marks = [100, 100, 100]
    print("Inside function:", marks)

student_marks = [75, 80, 90]
replace_marks(student_marks)

print("Outside function:", student_marks)
```

Output:

```text
Inside function: [100, 100, 100]
Outside function: [75, 80, 90]
```

The parameter `marks` is rebound to a new list inside the function. The caller's variable still refers to the original list.

### Returning a new collection

If you want to produce a new list without modifying the supplied list, return one:

```python
def add_mark(marks, new_mark):
    updated_marks = marks + [new_mark]
    return updated_marks

student_marks = [75, 80, 90]
new_marks = add_mark(student_marks, 95)

print("Original:", student_marks)
print("Updated:", new_marks)
```

Output:

```text
Original: [75, 80, 90]
Updated: [75, 80, 90, 95]
```

---

## 12. Function Design and Good Practices

### 12.1 Give functions meaningful names

Good:

```python
def calculate_average(marks):
    return sum(marks) / len(marks)
```

Less clear:

```python
def calc(x):
    return sum(x) / len(x)
```

A meaningful name communicates the purpose of the function.

### 12.2 Keep each function focused

A function should ideally perform one clear task.

```python
def add(a, b):
    return a + b

def display_result(result):
    print("Result:", result)

answer = add(10, 20)
display_result(answer)
```

### 12.3 Prefer returning values over printing inside calculation functions

```python
def calculate_area(length, width):
    return length * width
```

This allows the caller to print, store, compare, or use the result in another calculation.

### 12.4 Avoid unnecessary global variables

Prefer:

```python
def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(100, 3)
```

Rather than depending on variables that exist outside the function.

### 12.5 Validate inputs when necessary

```python
def divide(a, b):
    if b == 0:
        return None

    return a / b
```

This example uses `None` to indicate that division could not be performed. In a larger program, raising a suitable exception may communicate the error more clearly.

### 12.6 Use docstrings

A **docstring** is a string placed at the beginning of a function body to describe what the function does.

```python
def calculate_area(length, width):
    """Return the area of a rectangle."""
    return length * width
```

You can inspect it using:

```python
print(calculate_area.__doc__)
```

Output: `Return the area of a rectangle.`

For more complex functions, document important parameters, return values, and exceptions.

---

## 13. Practical Task: Build a Calculator Using Reusable Functions

### Objective

Build a simple calculator that performs arithmetic operations using separate functions.

The calculator should support:
- Addition.
- Subtraction.
- Multiplication.
- Division.
- Modulus.
- Exponentiation.

### Step 1: Create separate operation functions

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def modulus(a, b):
    if b == 0:
        return None
    return a % b

def power(a, b):
    return a ** b
```

Each function performs one operation and returns its result.

### Step 2: Create a menu function

```python
def show_menu():
    print("\n--- Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("0. Exit")
```

This function is responsible only for displaying the menu.

### Step 3: Create a function to perform the selected operation

```python
def calculate(choice, a, b):
    if choice == 1:
        return add(a, b)
    elif choice == 2:
        return subtract(a, b)
    elif choice == 3:
        return multiply(a, b)
    elif choice == 4:
        return divide(a, b)
    elif choice == 5:
        return modulus(a, b)
    elif choice == 6:
        return power(a, b)
    else:
        return None
```

This function uses the operation functions instead of repeating their calculations.

### Step 4: Create the main program flow

```python
def main():
    while True:
        show_menu()

        choice = int(input("Enter your choice: "))

        if choice == 0:
            print("Calculator closed")
            break

        if choice not in range(1, 7):
            print("Invalid choice")
            continue

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = calculate(choice, a, b)

        if result is None:
            print("Operation could not be performed")
        else:
            print("Result:", result)

main()
```

This is a basic version. It assumes that the user enters valid numeric input. Later topics such as exception handling can make it more robust.

### Step 5: Understand the function structure

| Function | Responsibility |
|---|---|
| `add()` | Adds two numbers |
| `subtract()` | Subtracts two numbers |
| `multiply()` | Multiplies two numbers |
| `divide()` | Divides two numbers with a zero check |
| `modulus()` | Calculates the remainder |
| `power()` | Calculates exponentiation |
| `show_menu()` | Displays available operations |
| `calculate()` | Selects and calls the correct operation |
| `main()` | Controls the program flow |

### Possible extensions

- Add floor division.
- Support repeated calculations until the user exits.
- Add input validation.
- Allow the user to choose whether to continue.
- Display a calculation history.
- Separate input handling from calculation logic.

---

## 14. Common Mistakes and Best Practices

### Mistake 1: Defining a function but never calling it

```python
def greet():
    print("Hello")
```

Nothing is displayed until the function is called:

```python
greet()
```

### Mistake 2: Forgetting parentheses when calling a function

```python
def greet():
    print("Hello")

greet
```

This refers to the function object but does not call it.

Correct:

```python
greet()
```

### Mistake 3: Confusing parameters and arguments

In:

```python
def add(a, b):
    return a + b

add(10, 20)
```

`a` and `b` are parameters. `10` and `20` are arguments.

### Mistake 4: Printing instead of returning

```python
def add(a, b):
    print(a + b)

result = add(10, 20)
```

`result` becomes `None`.

Use `return` when the caller needs the result:

```python
def add(a, b):
    return a + b
```

### Mistake 5: Forgetting that `return` ends a function

```python
def example():
    return 10
    print("Not executed")
```

The print statement is not reached.

### Mistake 6: Passing the wrong number of arguments

```python
def add(a, b):
    return a + b

add(10)
```

The required parameter `b` is missing.

### Mistake 7: Placing positional arguments after keyword arguments

Incorrect:

```python
def greet(name, age):
    print(name, age)

greet(name="Amit", 21)
```

Correct:

```python
greet("Amit", age=21)
```

### Mistake 8: Placing a required parameter after a default parameter

Incorrect:

```python
def order(quantity=1, item):
    print(item, quantity)
```

Correct:

```python
def order(item, quantity=1):
    print(item, quantity)
```

### Mistake 9: Using mutable default arguments carelessly

Avoid:

```python
def add_item(item, items=[]):
    items.append(item)
    return items
```

Prefer:

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

### Mistake 10: Assuming local variables are available everywhere

```python
def display():
    message = "Hello"

display()
print(message)
```

This raises `NameError` because `message` is local to `display()`.

### Mistake 11: Modifying a mutable argument without realizing it

```python
def update(items):
    items.append(100)
```

This changes the list supplied by the caller. If that is not intended, create and return a new collection.

### Mistake 12: Naming a variable after a built-in function

Avoid:

```python
sum = 100
```

This hides the built-in `sum()` name in the current scope.

Prefer:

```python
total = 100
```

### Best practices

- Use descriptive function names.
- Keep functions focused on one task.
- Use parameters instead of unnecessary global variables.
- Return calculation results rather than printing them inside every function.
- Use default arguments only when the default behavior is meaningful.
- Avoid mutable default arguments unless shared state is explicitly intended.
- Validate inputs where appropriate.
- Use docstrings for functions that need explanation.
- Be clear about whether a function mutates an object supplied by its caller.
- Keep the main program flow separate from reusable operations.

---

## 15. Independent Practice Questions

Write your solutions in `practice.py`. Try to implement the functions yourself before looking for examples. For each function, test normal values as well as suitable edge cases.

### A. Defining and calling functions

1. Define a function named `greet()` that displays a welcome message.
2. Define a function that displays your name, course, and college.
3. Define a function that prints the multiplication table of a number.
4. Define a function that prints all even numbers between two given limits.
5. Define a function that displays a list of names one by one.
6. Create a function and call it three times with different inputs.
7. Create two functions and call the second function from the first one.
8. Write a function that displays a menu of available program operations.

### B. Parameters and arguments

9. Define a function that accepts two numbers and prints their sum.
10. Define a function that accepts a name and displays a personalized greeting.
11. Define a function that accepts three numbers and displays their average.
12. Define a function that accepts a number and a multiplier.
13. Define a function that accepts a student's name and marks in three subjects.
14. Call a function using positional arguments.
15. Call the same function using keyword arguments.
16. Create a function with one required argument and two default arguments.
17. Demonstrate how changing the order of positional arguments can change a result.
18. Create a function that accepts a price and quantity, with quantity defaulting to one.

### C. Return values

19. Write a function that returns the square of a number.
20. Write a function that returns the cube of a number.
21. Write a function that returns the largest of two numbers.
22. Write a function that returns the largest of three numbers.
23. Write a function that returns both quotient and remainder.
24. Write a function that returns the area and perimeter of a rectangle.
25. Write a function that returns a list containing the even numbers from a supplied list.
26. Write a function that returns the factorial of a number.
27. Write a function that returns `True` if a number is prime and `False` otherwise.
28. Write a function that returns the count of vowels in a string.
29. Write a function that returns a dictionary containing a student's name, total marks, and average.
30. Create a function that returns a new list containing the squares of all numbers in the input list.

### D. Positional, keyword and default arguments

31. Create a function that accepts a name, age, and city. Call it using positional arguments.
32. Call the same function using keyword arguments in a different order.
33. Create a function with a default country argument.
34. Create a function that calculates the total price, with quantity defaulting to one.
35. Create a function that accepts a discount percentage with a default value.
36. Demonstrate how a caller can override a default argument.
37. Create a function that accepts required and optional information about a student.
38. Write a function that uses `None` as a default argument and creates a new list when no list is supplied.

### E. Scope and variable behavior

39. Create a global variable and access it inside a function.
40. Create a local variable inside a function and demonstrate that it cannot be accessed outside.
41. Create a local variable with the same name as a global variable and observe which value is used.
42. Use the `global` keyword to update a global counter.
43. Create a nested function that reads a variable from its enclosing function.
44. Use `nonlocal` to update a variable in an enclosing function.
45. Write a function that modifies a list passed as an argument.
46. Write a function that reassigns its local parameter and observe the caller's variable.
47. Write a function that returns a new list instead of modifying the supplied list.
48. Create a program that demonstrates local, enclosing, global, and built-in name lookup.

### F. Practical function-building tasks

49. Create separate functions for addition, subtraction, multiplication, and division.
50. Build a menu-driven calculator that uses reusable operation functions.
51. Extend the calculator to support modulus, exponentiation, and floor division.
52. Write a function that calculates the average of a list and handles an empty list appropriately.
53. Write a function that accepts a list of marks and returns the highest, lowest, total, and average.
54. Write a function that accepts a list of numbers and returns separate even and odd lists.
55. Write a function that accepts a list of product dictionaries and returns the product with the highest price.
56. Write a function that accepts a sentence and returns the number of words.
57. Write a function that accepts a list of names and returns a new list containing only names that begin with a specified letter.
58. Write a function that accepts a list of transaction amounts and returns the total income and total expenses separately.
59. Write a function that validates whether a supplied age is within an allowed range.
60. Divide a small student-result program into reusable functions for input, total calculation, average calculation, grade calculation, and result display.

---

## 16. Interview and Revision Questions

1. What is a function in Python?
2. Why are functions used?
3. Which keyword is used to define a function?
4. Does defining a function automatically execute its body?
5. What is a function call?
6. What is the difference between a parameter and an argument?
7. What is a return value?
8. What happens if a function does not contain an explicit `return` statement?
9. What is the difference between `print()` and `return`?
10. Can a function return multiple values?
11. How does Python represent multiple returned values?
12. What happens when Python executes a `return` statement?
13. What are positional arguments?
14. What are keyword arguments?
15. What are default arguments?
16. Can positional and keyword arguments be used in the same call?
17. Why must positional arguments come before keyword arguments in a function call?
18. Why must required parameters generally come before default parameters?
19. When is a default argument value evaluated?
20. What is the mutable default argument problem?
21. Why is `None` commonly used as a default value for optional lists or dictionaries?
22. What is variable scope?
23. What is a local variable?
24. What is a global variable?
25. What does the `global` keyword do?
26. What is an enclosing scope?
27. What does the `nonlocal` keyword do?
28. What is the LEGB rule?
29. Can a function access a global variable?
30. What happens when a local variable has the same name as a global variable?
31. How are mutable objects affected when passed to functions?
32. What is the difference between mutating an argument and rebinding a parameter?
33. Why should unnecessary global variables be avoided?
34. What is a docstring?
35. Why is it useful to divide a calculator into separate functions?
36. What makes a function reusable and easy to maintain?

---

## 17. Quick Summary

- A function is a reusable block of code designed to perform a task.
- Use `def` to define a function and parentheses to call it.
- Parameters are names in a function definition; arguments are values supplied in a call.
- Positional arguments are matched by order.
- Keyword arguments are matched by parameter name.
- Default arguments provide values when callers omit optional arguments.
- Required parameters must come before default parameters.
- Avoid mutable default arguments when a fresh object is expected for each call. Use `None` and create the object inside the function.
- `return` sends a value back to the caller and ends the current function call.
- A function without an explicit return value returns `None`.
- `print()` displays information; `return` makes a result available to the caller.
- Local variables belong to their function scope.
- Global variables are defined at the module level.
- `global` allows assignment to a global name from inside a function.
- `nonlocal` allows assignment to a name in an enclosing function scope.
- Python uses the LEGB order for ordinary name lookup.
- Functions can modify mutable objects passed to them, so be clear about whether a function changes caller-owned data.
- Good functions have meaningful names, clear responsibilities, and useful return values.

The central goal of this lesson is to write programs as collections of small, reusable functions. This makes larger programs easier to understand, test, debug, and extend.
