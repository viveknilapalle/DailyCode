# Day 11 — Built-in Functions

## 1. Introduction to Python Built-in Functions

Python provides many functions that are available without importing any module. These are called **built-in functions**.

Built-in functions help perform common operations such as:

- Finding the length of a collection.
- Calculating totals and identifying minimum or maximum values.
- Sorting and reversing data.
- Checking whether elements satisfy a condition.
- Transforming or filtering collections.
- Performing numeric calculations.
- Checking an object's type.

You can use these functions directly in your Python program.

```python
numbers = [12, 5, 18, 7, 10]

print(len(numbers))
print(sum(numbers))
print(max(numbers))
```

Output:

```text
5
52
18
```

This day focuses on commonly used built-in functions for working with data.

---

## 2. `len()` — Find the Length of an Object

The `len()` function returns the number of items in an object.

### Syntax

```python
len(object)
```

### Argument

- `object`: An object that contains a length, such as a string, list, tuple, set, dictionary, or range.

### Return value

- Returns an integer representing the number of items.
- Raises `TypeError` if the object does not support length.

### Examples

**With a string:**

```python
name = "Python"
print(len(name))
```

Output:

```text
6
```

**With a list:**

```python
marks = [78, 85, 92, 67]
print(len(marks))
```

Output:

```text
4
```

**With a dictionary:**

```python
student = {
    "name": "Amit",
    "age": 21,
    "course": "Python"
}

print(len(student))
```

Output:

```text
3
```

For a dictionary, `len()` counts the number of key-value pairs, not the total number of individual keys and values separately.

### Common use cases

- Checking whether a collection is empty.
- Finding the number of records.
- Validating input length.
- Counting characters in a string.

```python
username = input("Enter username: ")

if len(username) >= 5:
    print("Valid username length")
else:
    print("Username must contain at least 5 characters")
```

An empty collection has a length of zero:

```python
items = []

if len(items) == 0:
    print("The collection is empty")
```

A more Pythonic alternative for checking emptiness is:

```python
if not items:
    print("The collection is empty")
```

---

## 3. `sum()` — Calculate the Total

The `sum()` function calculates the sum of items in an iterable containing numeric values.

### Syntax

```python
sum(iterable, start=0)
```

### Arguments

- `iterable`: An iterable containing values that can be added together, commonly numbers.
- `start`: An optional value added to the total. Its default value is `0`.

### Return value

Returns the total as a number.

### Examples

**Sum of a list:**

```python
numbers = [10, 20, 30, 40]
print(sum(numbers))
```

Output:

```text
100
```

**Using the `start` argument:**

```python
numbers = [10, 20, 30]
print(sum(numbers, 100))
```

Output:

```text
160
```

Calculation:

```text
100 + 10 + 20 + 30 = 160
```

**Sum of tuple values:**

```python
marks = (75, 80, 90)
total = sum(marks)

print(total)
```

Output:

```text
245
```

**Calculate an average using `sum()` and `len()`:**

```python
marks = [75, 80, 90, 85]

average = sum(marks) / len(marks)

print("Average:", average)
```

Output:

```text
Average: 82.5
```

### Important points

- `sum()` is intended for numeric addition, not joining strings.
- An empty iterable returns the `start` value, which is `0` by default.
- Values must support addition with the start value.

```python
print(sum([]))
print(sum([], 10))
```

Output:

```text
0
10
```

---

## 4. `min()` — Find the Smallest Value

The `min()` function returns the smallest item from an iterable or the smallest among multiple arguments.

### Syntax

```python
min(iterable, *, key=None)
min(arg1, arg2, *args, key=None)
```

### Arguments

- `iterable`: An iterable containing comparable values.
- `arg1`, `arg2`, `*args`: Two or more individual values to compare.
- `key`: An optional function used to determine the comparison value for each item.

### Return value

Returns the smallest item according to the comparison.

### Examples

**Find the minimum number:**

```python
numbers = [45, 12, 89, 23, 7]

print(min(numbers))
```

Output:

```text
7
```

**Compare individual values:**

```python
print(min(10, 5, 20, 3))
```

Output:

```text
3
```

**Find the shortest string using `key=len`:**

```python
words = ["apple", "kiwi", "banana", "fig"]

shortest = min(words, key=len)

print(shortest)
```

Output:

```text
fig
```

Here, `key=len` tells Python to compare strings based on their lengths. The function still returns the original string.

**Find the student with the lowest marks:**

```python
students = [
    {"name": "Amit", "marks": 85},
    {"name": "Neha", "marks": 72},
    {"name": "Rahul", "marks": 91}
]

lowest = min(students, key=lambda student: student["marks"])

print(lowest)
```

Output:

```text
{'name': 'Neha', 'marks': 72}
```

### Important points

- Calling `min()` with an empty iterable raises `ValueError`.
- Items must be comparable with one another.
- `key` changes how items are compared, not what item is returned.

---

## 5. `max()` — Find the Largest Value

The `max()` function returns the largest item from an iterable or the largest among multiple arguments.

### Syntax

```python
max(iterable, *, key=None)
max(arg1, arg2, *args, key=None)
```

### Arguments

- `iterable`: An iterable containing comparable values.
- `arg1`, `arg2`, `*args`: Two or more individual values to compare.
- `key`: An optional function used to determine the comparison value for each item.

### Return value

Returns the largest item according to the comparison.

### Examples

**Find the maximum number:**

```python
numbers = [45, 12, 89, 23, 7]

print(max(numbers))
```

Output:

```text
89
```

**Find the longest string:**

```python
words = ["apple", "watermelon", "kiwi", "banana"]

longest = max(words, key=len)

print(longest)
```

Output:

```text
watermelon
```

**Find the student with the highest marks:**

```python
students = [
    {"name": "Amit", "marks": 85},
    {"name": "Neha", "marks": 72},
    {"name": "Rahul", "marks": 91}
]

top_student = max(students, key=lambda student: student["marks"])

print(top_student["name"])
```

Output:

```text
Rahul
```

### Using `min()` and `max()` together

```python
temperatures = [28, 32, 25, 35, 30]

print("Minimum:", min(temperatures))
print("Maximum:", max(temperatures))
```

Output:

```text
Minimum: 25
Maximum: 35
```

### Important points

- Calling `max()` with an empty iterable raises `ValueError`.
- The `key` argument is useful when working with dictionaries, records, strings, or custom objects.
- If multiple items have the same comparison value, the first encountered item is returned.

---

## 6. `sorted()` — Create a Sorted List

The `sorted()` function returns a new list containing the items of an iterable in sorted order.

### Syntax

```python
sorted(iterable, *, key=None, reverse=False)
```

### Arguments

- `iterable`: The collection or iterable to sort.
- `key`: An optional function that produces a comparison key for each item.
- `reverse`: If `True`, sorts in descending order. The default is `False`.

### Return value

Always returns a **new list**, regardless of the input iterable's type.

### Examples

**Sort numbers in ascending order:**

```python
numbers = [40, 10, 30, 20]

result = sorted(numbers)

print(result)
```

Output:

```text
[10, 20, 30, 40]
```

**Sort in descending order:**

```python
numbers = [40, 10, 30, 20]

result = sorted(numbers, reverse=True)

print(result)
```

Output:

```text
[40, 30, 20, 10]
```

**Sort strings alphabetically:**

```python
names = ["Ravi", "Amit", "Neha", "Kiran"]

print(sorted(names))
```

Output:

```text
['Amit', 'Kiran', 'Neha', 'Ravi']
```

**Sort strings by length:**

```python
words = ["watermelon", "fig", "apple", "kiwi"]

print(sorted(words, key=len))
```

Output:

```text
['fig', 'kiwi', 'apple', 'watermelon']
```

**Sort dictionaries using a value:**

```python
students = [
    {"name": "Amit", "marks": 85},
    {"name": "Neha", "marks": 72},
    {"name": "Rahul", "marks": 91}
]

result = sorted(students, key=lambda student: student["marks"])

for student in result:
    print(student["name"], student["marks"])
```

Output:

```text
Neha 72
Amit 85
Rahul 91
```

**Sort by multiple criteria:**

```python
students = [
    {"name": "Amit", "marks": 85},
    {"name": "Neha", "marks": 85},
    {"name": "Rahul", "marks": 91},
    {"name": "Kiran", "marks": 72}
]

result = sorted(
    students,
    key=lambda student: (-student["marks"], student["name"])
)

for student in result:
    print(student["name"], student["marks"])
```

This sorts by marks in descending order and then by name in ascending order.

### `sorted()` vs `list.sort()`

Both can sort list data, but they behave differently.

| Feature | `sorted()` | `list.sort()` |
|---|---|---|
| Works with | Any iterable | Lists only |
| Returns | A new sorted list | `None` |
| Changes original list | No | Yes |
| Supports `key` | Yes | Yes |
| Supports `reverse` | Yes | Yes |

Example:

```python
numbers = [30, 10, 20]

new_numbers = sorted(numbers)

print(numbers)
print(new_numbers)
```

Output:

```text
[30, 10, 20]
[10, 20, 30]
```

Using `list.sort()`:

```python
numbers = [30, 10, 20]

result = numbers.sort()

print(numbers)
print(result)
```

Output:

```text
[10, 20, 30]
None
```

### Important points

- `sorted()` does not modify the original iterable.
- The returned value is always a list.
- Sorting requires values to be comparable, unless a suitable `key` is supplied.
- Python sorting is stable: items with equal sort keys retain their relative order.

---

## 7. `reversed()` — Reverse an Iterable

The `reversed()` function returns an iterator that accesses the elements of a reversible sequence in reverse order.

### Syntax

```python
reversed(sequence)
```

### Argument

- `sequence`: An object that supports the reverse sequence protocol, such as a list, tuple, or string.

### Return value

Returns a reverse iterator, not a list.

### Examples

**Reverse a list:**

```python
numbers = [10, 20, 30, 40]

result = reversed(numbers)

print(list(result))
```

Output:

```text
[40, 30, 20, 10]
```

**Reverse a string:**

```python
word = "Python"

result = reversed(word)

print("".join(result))
```

Output:

```text
nohtyP
```

**Iterate in reverse order:**

```python
names = ["Amit", "Neha", "Rahul"]

for name in reversed(names):
    print(name)
```

Output:

```text
Rahul
Neha
Amit
```

### `reversed()` vs slicing

A sequence can also be reversed using slicing:

```python
numbers = [10, 20, 30, 40]

print(numbers[::-1])
print(list(reversed(numbers)))
```

Both produce the same order, but the expressions work differently:

- `numbers[::-1]` creates a new sequence using slicing.
- `reversed(numbers)` returns a reverse iterator.
- `reversed()` is useful when you want to process items in reverse order without immediately creating another list.

### Important points

- `reversed()` returns an iterator.
- Use `list()` if you need a list result.
- A general iterable is not necessarily reversible. For example, a generator cannot normally be passed directly to `reversed()`.
- The original list is not reversed or modified.

---

## 8. `any()` — Check Whether At Least One Item Is True

The `any()` function checks whether at least one item in an iterable evaluates to `True`.

### Syntax

```python
any(iterable)
```

### Argument

- `iterable`: An iterable containing values or Boolean expressions.

### Return value

- Returns `True` if at least one item is truthy.
- Returns `False` if all items are falsy or the iterable is empty.

### Examples

**Check Boolean values:**

```python
values = [False, False, True, False]

print(any(values))
```

Output:

```text
True
```

**Check whether any number is negative:**

```python
numbers = [10, 20, -5, 30]

has_negative = any(number < 0 for number in numbers)

print(has_negative)
```

Output:

```text
True
```

**Check whether any student has failed:**

```python
marks = [75, 82, 28, 90]

has_failed = any(mark < 35 for mark in marks)

print(has_failed)
```

Output:

```text
True
```

The expression inside `any()` is a generator expression. Python checks its values until it finds a truthy result.

### Empty iterable

```python
print(any([]))
```

Output:

```text
False
```

---

## 9. `all()` — Check Whether Every Item Is True

The `all()` function checks whether every item in an iterable evaluates to `True`.

### Syntax

```python
all(iterable)
```

### Argument

- `iterable`: An iterable containing values or Boolean expressions.

### Return value

- Returns `True` if every item is truthy.
- Returns `False` if at least one item is falsy.
- Returns `True` for an empty iterable.

### Examples

**Check Boolean values:**

```python
values = [True, True, True]

print(all(values))
```

Output:

```text
True
```

**Check whether all numbers are positive:**

```python
numbers = [10, 20, 30, 40]

result = all(number > 0 for number in numbers)

print(result)
```

Output:

```text
True
```

**Validate all marks:**

```python
marks = [75, 82, 68, 90]

valid = all(0 <= mark <= 100 for mark in marks)

print(valid)
```

Output:

```text
True
```

**Check whether all usernames are non-empty:**

```python
usernames = ["amit", "neha", "rahul"]

result = all(username.strip() for username in usernames)

print(result)
```

Output:

```text
True
```

### Empty iterable

```python
print(all([]))
```

Output:

```text
True
```

This behavior can be surprising. It means there is no item that violates the condition. If an application requires at least one item as well as all items passing a condition, check the collection's length separately.

```python
marks = []

valid = bool(marks) and all(0 <= mark <= 100 for mark in marks)
```

---

## 10. `any()` vs `all()`

| Feature | `any()` | `all()` |
|---|---|---|
| Main question | Is at least one item truthy? | Are all items truthy? |
| Returns `True` when | One or more items are truthy | Every item is truthy |
| Returns `False` when | All items are falsy | At least one item is falsy |
| Empty iterable | `False` | `True` |

Example:

```python
numbers = [2, 4, 6, 7]

print(any(number % 2 != 0 for number in numbers))
print(all(number % 2 == 0 for number in numbers))
```

Output:

```text
True
False
```

Both functions use short-circuit evaluation:

- `any()` stops after finding the first truthy item.
- `all()` stops after finding the first falsy item.

This can make them efficient for large iterables.

---

## 11. `map()` — Transform Every Item

The `map()` function applies a function to every item in an iterable and produces an iterator containing the transformed results.

### Syntax

```python
map(function, iterable, ...)
```

### Arguments

- `function`: The function to apply to each item.
- `iterable`: One or more iterables whose items are passed to the function.

When multiple iterables are supplied, the function must accept the corresponding number of arguments.

### Return value

Returns a map iterator. Convert it to a list, tuple, or another collection when you need to store or display all results at once.

### Examples

**Convert strings to integers:**

```python
values = ["10", "20", "30", "40"]

numbers = map(int, values)

print(list(numbers))
```

Output:

```text
[10, 20, 30, 40]
```

**Square every number:**

```python
numbers = [1, 2, 3, 4, 5]

squares = map(lambda number: number ** 2, numbers)

print(list(squares))
```

Output:

```text
[1, 4, 9, 16, 25]
```

**Use a named function:**

```python
def calculate_discount(price):
    return price * 0.90

prices = [100, 200, 300]

discounted_prices = map(calculate_discount, prices)

print(list(discounted_prices))
```

Output:

```text
[90.0, 180.0, 270.0]
```

**Use `map()` with two iterables:**

```python
numbers1 = [1, 2, 3]
numbers2 = [10, 20, 30]

result = map(lambda a, b: a + b, numbers1, numbers2)

print(list(result))
```

Output:

```text
[11, 22, 33]
```

By default, `map()` stops when the shortest iterable is exhausted.

### Important points

- `map()` returns an iterator, not a list.
- It evaluates transformations lazily as values are requested.
- A map iterator is consumed as it is iterated over.
- The function must accept the number of arguments supplied by the iterables.

---

## 12. `filter()` — Select Items That Match a Condition

The `filter()` function selects items from an iterable for which a given function returns a truthy value.

### Syntax

```python
filter(function, iterable)
```

### Arguments

- `function`: A function that evaluates each item. It should return a truthy or falsy result.
- `iterable`: The collection of items to examine.

If `function` is `None`, `filter()` keeps items that are themselves truthy.

### Return value

Returns a filter iterator containing the selected original items.

### Examples

**Filter even numbers:**

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = filter(lambda number: number % 2 == 0, numbers)

print(list(result))
```

Output:

```text
[2, 4, 6, 8]
```

**Filter numbers greater than 10:**

```python
numbers = [5, 12, 8, 20, 3, 15]

result = filter(lambda number: number > 10, numbers)

print(list(result))
```

Output:

```text
[12, 20, 15]
```

**Filter strings with a minimum length:**

```python
names = ["Amit", "Rohit", "Neha", "Alexander"]

result = filter(lambda name: len(name) >= 5, names)

print(list(result))
```

Output:

```text
['Rohit', 'Alexander']
```

**Filter using a named function:**

```python
def is_passed(mark):
    return mark >= 35

marks = [25, 67, 32, 89, 45]

passed = filter(is_passed, marks)

print(list(passed))
```

Output:

```text
[67, 89, 45]
```

**Using `None` as the function:**

```python
values = [0, 1, "", "Python", None, False, 10]

result = filter(None, values)

print(list(result))
```

Output:

```text
[1, 'Python', 10]
```

This removes falsy values such as `0`, `""`, `None`, and `False`.

### Important points

- `filter()` returns an iterator.
- It keeps original items that pass the condition; it does not transform them.
- Use `map()` when you want to transform items.
- Use `filter()` when you want to select items.

---

## 13. `map()` vs `filter()` vs Comprehensions

| Feature | `map()` | `filter()` | Comprehension |
|---|---|---|---|
| Main purpose | Transform items | Select items | Transform and/or select |
| Output | Iterator | Iterator | Usually a new collection |
| Function/condition | Applies a function | Tests a condition | Uses an expression and optional condition |
| Typical result | Transformed values | Original matching values | New values or matching original values |

Example using the same data:

```python
numbers = [1, 2, 3, 4, 5, 6]

# Transform each number
squares = map(lambda x: x ** 2, numbers)

# Select even numbers
evens = filter(lambda x: x % 2 == 0, numbers)

# Transform only even numbers
even_squares = [x ** 2 for x in numbers if x % 2 == 0]

print(list(squares))
print(list(evens))
print(even_squares)
```

Output:

```text
[1, 4, 9, 16, 25, 36]
[2, 4, 6]
[4, 16, 36]
```

Use the approach that makes the operation easiest to read. Comprehensions are often concise for simple transformations and filtering, while `map()` and `filter()` can be useful when working with existing functions or iterators.

---

## 14. `abs()` — Absolute Value

The `abs()` function returns the absolute value of a number.

The absolute value represents the distance of a number from zero, without considering its sign.

### Syntax

```python
abs(number)
```

### Argument

- `number`: An integer, floating-point number, or another numeric object that supports absolute value.

### Return value

Returns the absolute value of the supplied number.

### Examples

```python
print(abs(10))
print(abs(-10))
print(abs(-15.75))
```

Output:

```text
10
10
15.75
```

**Calculate the difference between two values:**

```python
a = 25
b = 40

difference = abs(a - b)

print(difference)
```

Output:

```text
15
```

**Check whether two values are within a tolerance:**

```python
actual = 10.02
expected = 10.00

if abs(actual - expected) <= 0.05:
    print("Values are close enough")
else:
    print("Values are different")
```

Output:

```text
Values are close enough
```

---

## 15. `round()` — Round a Number

The `round()` function rounds a number to a specified number of decimal places.

### Syntax

```python
round(number, ndigits=None)
```

### Arguments

- `number`: The numeric value to round.
- `ndigits`: Optional number of decimal places.
  - Positive: rounds to that many digits after the decimal point.
  - Zero: rounds to the nearest integer.
  - Negative: rounds to positions to the left of the decimal point.
  - If omitted or `None`, returns an integer for built-in `int` and `float` inputs.

### Return value

Returns the rounded numeric value.

### Examples

**Round to the nearest integer:**

```python
print(round(10.4))
print(round(10.6))
```

Output:

```text
10
11
```

**Round to two decimal places:**

```python
price = 123.45678

print(round(price, 2))
```

Output:

```text
123.46
```

**Round to a specified number of places:**

```python
number = 1234.567

print(round(number, 1))
print(round(number, 0))
print(round(number, -1))
print(round(number, -2))
```

Typical output:

```text
1234.6
1235.0
1230.0
1200.0
```

**Use `round()` with an average:**

```python
marks = [78, 85, 92, 88]

average = sum(marks) / len(marks)

print(round(average, 2))
```

Output:

```text
85.75
```

### Important: Python's rounding behavior

Python uses **round half to even** for exact halfway cases. This means a value exactly halfway between two possible rounded values is rounded toward the value with an even last digit.

```python
print(round(2.5))
print(round(3.5))
print(round(4.5))
```

Output:

```text
2
4
4
```

Floating-point representation can also affect results because many decimal fractions cannot be represented exactly in binary floating-point.

```python
print(round(2.675, 2))
```

The result may be `2.67`, rather than the `2.68` some people expect, because the stored floating-point value is not exactly the decimal value `2.675`.

For financial calculations requiring exact decimal arithmetic, Python's `decimal` module is generally more appropriate than binary floating-point.

---

## 16. `divmod()` — Quotient and Remainder Together

The `divmod()` function returns the quotient and remainder of a division operation.

### Syntax

```python
divmod(a, b)
```

### Arguments

- `a`: The dividend.
- `b`: The divisor. It must not be zero.

### Return value

Returns a tuple:

```python
(quotient, remainder)
```

For integer operands, the values correspond to:

```python
(a // b, a % b)
```

### Examples

```python
result = divmod(17, 5)

print(result)
```

Output:

```text
(3, 2)
```

This means:

- Quotient = `3`
- Remainder = `2`

**Unpack the result:**

```python
quotient, remainder = divmod(17, 5)

print("Quotient:", quotient)
print("Remainder:", remainder)
```

**Convert seconds into minutes and seconds:**

```python
total_seconds = 145

minutes, seconds = divmod(total_seconds, 60)

print(minutes, "minutes and", seconds, "seconds")
```

Output:

```text
2 minutes and 25 seconds
```

**Convert days into weeks and remaining days:**

```python
total_days = 25

weeks, days = divmod(total_days, 7)

print(weeks, "weeks and", days, "days")
```

Output:

```text
3 weeks and 4 days
```

### Important points

- `divmod(a, b)` is equivalent to `(a // b, a % b)` for the corresponding operands.
- Dividing by zero raises `ZeroDivisionError`.
- It is useful when both quotient and remainder are needed.

---

## 17. `isinstance()` — Check an Object's Type

The `isinstance()` function checks whether an object is an instance of a specified class or of a class that inherits from it.

### Syntax

```python
isinstance(object, classinfo)
```

### Arguments

- `object`: The value or object to check.
- `classinfo`: A type, class, or tuple of types/classes.

### Return value

Returns a Boolean:

- `True` if the object is an instance of the specified type or class.
- `False` otherwise.

### Examples

**Check basic data types:**

```python
age = 21
name = "Amit"
price = 99.5

print(isinstance(age, int))
print(isinstance(name, str))
print(isinstance(price, float))
```

Output:

```text
True
True
True
```

**Check against multiple types:**

```python
value = 10

print(isinstance(value, (int, float)))
```

Output:

```text
True
```

The tuple `(int, float)` means the object can be an instance of either type.

**Validate user data:**

```python
def calculate_total(price, quantity):
    if not isinstance(price, (int, float)):
        raise TypeError("Price must be numeric")

    if not isinstance(quantity, int):
        raise TypeError("Quantity must be an integer")

    return price * quantity

print(calculate_total(100.5, 3))
```

Output:

```text
301.5
```

**Check collection types:**

```python
data = [10, 20, 30]

if isinstance(data, list):
    print("Data is a list")
```

Output:

```text
Data is a list
```

### `isinstance()` vs `type()`

Both can be used to inspect types, but they are not identical.

```python
value = True

print(type(value) == int)
print(isinstance(value, int))
```

Output:

```text
False
True
```

Why?

In Python, `bool` is a subclass of `int`. Therefore, `isinstance(True, int)` returns `True`.

Use:

- `isinstance()` when inheritance should be respected.
- `type(value) is SomeType` when you specifically need the exact type and do not want subclasses to match.

For most type checks in ordinary Python code, `isinstance()` is the preferred choice.

---

## 18. Quick Reference: Functions Covered

| Function | Main purpose | Return value |
|---|---|---|
| `len(obj)` | Count items | Integer |
| `sum(iterable, start=0)` | Add numeric items | Number |
| `min(iterable, key=None)` | Find smallest item | Item |
| `max(iterable, key=None)` | Find largest item | Item |
| `sorted(iterable, key=None, reverse=False)` | Sort items | New list |
| `reversed(sequence)` | Iterate in reverse | Reverse iterator |
| `any(iterable)` | Check whether at least one item is truthy | Boolean |
| `all(iterable)` | Check whether every item is truthy | Boolean |
| `map(function, iterable, ...)` | Transform items | Map iterator |
| `filter(function, iterable)` | Select matching items | Filter iterator |
| `abs(number)` | Get absolute value | Number |
| `round(number, ndigits=None)` | Round a number | Number |
| `divmod(a, b)` | Get quotient and remainder | Tuple |
| `isinstance(obj, classinfo)` | Check an object's type | Boolean |

---

## 19. Choosing the Right Built-in Function

Consider what you need to do before selecting a function.

| Requirement | Function |
|---|---|
| Count the number of items | `len()` |
| Calculate a total | `sum()` |
| Find the smallest value | `min()` |
| Find the largest value | `max()` |
| Get a sorted copy | `sorted()` |
| Process items in reverse order | `reversed()` |
| Check whether at least one condition is true | `any()` |
| Check whether all conditions are true | `all()` |
| Apply a transformation to every item | `map()` |
| Keep only items that satisfy a condition | `filter()` |
| Remove the negative sign from a numeric value | `abs()` |
| Round a numeric value | `round()` |
| Get quotient and remainder together | `divmod()` |
| Check whether a value belongs to a type or class | `isinstance()` |

---

## 20. Practical Data-Processing Examples

These examples combine several built-in functions to solve common data-processing problems.

### Example 1: Analyze a list of marks

```python
marks = [78, 85, 92, 67, 88, 95, 73]

total = sum(marks)
count = len(marks)
average = round(total / count, 2)
highest = max(marks)
lowest = min(marks)
sorted_marks = sorted(marks)

print("Total:", total)
print("Count:", count)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Sorted marks:", sorted_marks)
```

This program uses:

- `sum()` to calculate the total.
- `len()` to count the marks.
- `round()` to limit the average to two decimal places.
- `max()` and `min()` to identify the highest and lowest marks.
- `sorted()` to produce an ordered list.

### Example 2: Separate passing marks

```python
marks = [25, 67, 32, 89, 45, 30, 76]

passing_marks = list(filter(lambda mark: mark >= 35, marks))
failing_marks = list(filter(lambda mark: mark < 35, marks))

print("Passed:", passing_marks)
print("Failed:", failing_marks)
```

### Example 3: Apply a discount to product prices

```python
prices = [500, 800, 1200, 1500]

discounted_prices = list(
    map(lambda price: round(price * 0.90, 2), prices)
)

print(discounted_prices)
```

This applies a 10% discount to every price.

### Example 4: Check data validity

```python
marks = [75, 82, 68, 90]

is_valid = (
    len(marks) > 0
    and all(isinstance(mark, (int, float)) for mark in marks)
    and all(0 <= mark <= 100 for mark in marks)
)

print("Valid marks:", is_valid)
```

This checks that:

1. The collection is not empty.
2. Every item is numeric.
3. Every mark is between 0 and 100.

Note: Because `bool` is a subclass of `int`, `isinstance(True, (int, float))` is also `True`. If Boolean values must be rejected, add an explicit Boolean check.

### Example 5: Find the top three scores

```python
scores = [78, 95, 88, 92, 67, 95, 81]

top_three = sorted(scores, reverse=True)[:3]

print(top_three)
```

Output:

```text
[95, 95, 92]
```

This returns the top three entries, so duplicate scores can appear.

### Example 6: Check whether a collection contains invalid values

```python
ages = [18, 21, 25, -2, 30]

has_invalid_age = any(age < 0 for age in ages)

print(has_invalid_age)
```

Output:

```text
True
```

### Example 7: Convert a list of numeric strings

```python
values = ["12", "25", "38", "41"]

numbers = list(map(int, values))

print(numbers)
print("Total:", sum(numbers))
```

Output:

```text
[12, 25, 38, 41]
Total: 116
```

This example assumes all strings contain valid integer representations. Invalid input such as `"12.5"` or `"abc"` will raise `ValueError` when converted using `int()`.

---

## 21. Common Mistakes and Best Practices

### Mistake 1: Forgetting that `map()` and `filter()` return iterators

```python
numbers = [1, 2, 3]

result = map(lambda x: x * 2, numbers)

print(result)
```

This displays a map object representation, not the transformed values.

Correct:

```python
print(list(result))
```

### Mistake 2: Trying to reuse an exhausted iterator

```python
numbers = [1, 2, 3]

result = map(lambda x: x * 2, numbers)

print(list(result))
print(list(result))
```

The second list is empty because the iterator was already consumed.

If you need the values multiple times, store them in a list:

```python
result = list(map(lambda x: x * 2, numbers))

print(result)
print(result)
```

### Mistake 3: Expecting `sorted()` to modify the original list

```python
numbers = [3, 1, 2]

sorted(numbers)

print(numbers)
```

The original list remains unchanged.

Correct:

```python
numbers = sorted(numbers)
```

Or use:

```python
numbers.sort()
```

### Mistake 4: Expecting `reversed()` to return a list

```python
numbers = [1, 2, 3]

result = reversed(numbers)

print(result)
```

`reversed()` returns an iterator.

Correct:

```python
print(list(reversed(numbers)))
```

### Mistake 5: Calling `min()` or `max()` on an empty collection

```python
numbers = []

print(max(numbers))
```

This raises `ValueError`.

Check the collection first:

```python
if numbers:
    print(max(numbers))
else:
    print("No data available")
```

### Mistake 6: Dividing by zero while calculating an average

```python
numbers = []

average = sum(numbers) / len(numbers)
```

This raises `ZeroDivisionError`.

Safer:

```python
if numbers:
    average = sum(numbers) / len(numbers)
else:
    average = 0
```

Choose an appropriate empty-data behavior for the application. Returning `0` is only one possible choice; sometimes `None` or an explicit error is more meaningful.

### Mistake 7: Confusing transformation and filtering

- `map()` transforms each item.
- `filter()` selects original items based on a condition.

```python
numbers = [1, 2, 3, 4, 5]

doubled = list(map(lambda x: x * 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

### Mistake 8: Misunderstanding `all()` with an empty iterable

```python
print(all([]))
```

This returns `True`. If at least one item is required, check that the iterable is not empty separately.

### Mistake 9: Assuming `round()` always follows the usual half-up rule

Python uses round-half-to-even for exact halfway cases. Floating-point representation can also influence decimal rounding. Be careful when performing financial calculations.

### Mistake 10: Forgetting that Booleans are integers in Python's type hierarchy

```python
print(isinstance(True, int))
```

Output:

```text
True
```

If a task requires a number but does not permit Boolean values, validate that separately.

### Best practices

- Use built-in functions when they make code simpler and clearer.
- Use `key` with `min()`, `max()`, and `sorted()` to work with structured records.
- Convert iterators to lists only when you need to store or reuse all results.
- Check for empty collections before operations that require at least one value.
- Use `any()` and `all()` for concise condition checks.
- Use named functions instead of complicated lambda expressions when the transformation is complex.
- Choose `isinstance()` when subclass compatibility is intended.
- Prefer readable code over using a built-in function merely to make a statement shorter.

---

## 22. Independent Practice Questions

Write your solutions in `practice.py`. Try solving the questions without looking up solutions first. Use the built-in functions covered in this lesson wherever appropriate.

### A. Basic function practice

1. Create a list of ten numbers and find its length using `len()`.
2. Calculate the sum of all elements in a list using `sum()`.
3. Find the smallest and largest values in a list using `min()` and `max()`.
4. Calculate the average of a list of numbers using `sum()` and `len()`.
5. Find the length of each word in a list of strings.
6. Sort a list of integers in ascending order.
7. Sort a list of integers in descending order.
8. Sort a list of names alphabetically.
9. Reverse a list using `reversed()`.
10. Reverse a string using `reversed()` and `join()`.

### B. `any()` and `all()` practice

11. Check whether a list contains at least one negative number using `any()`.
12. Check whether all numbers in a list are positive using `all()`.
13. Check whether any student has scored below 35.
14. Check whether all marks are between 0 and 100.
15. Check whether all strings in a list are non-empty after removing surrounding whitespace.
16. Check whether any word in a list has more than ten characters.
17. Check whether all numbers in a list are even.
18. Check whether at least one number in a list is divisible by both 3 and 5.

### C. `map()` and `filter()` practice

19. Use `map()` to calculate the square of every number in a list.
20. Use `map()` to convert a list of numeric strings into integers.
21. Use `map()` to convert a list of Celsius temperatures into Fahrenheit.
22. Use `map()` to capitalize every name in a list.
23. Use `filter()` to select all even numbers from a list.
24. Use `filter()` to select numbers greater than 50.
25. Use `filter()` to select words containing more than five characters.
26. Use `filter()` to select students who passed, where passing marks are 35.
27. Use `filter(None, values)` to remove falsy values from a list.
28. Use `map()` with two lists to calculate the sum of corresponding elements.

### D. Numeric function practice

29. Use `abs()` to calculate the difference between two user-entered numbers.
30. Round a floating-point number to two decimal places.
31. Calculate the average of five numbers and round it to two decimal places.
32. Use `divmod()` to convert a total number of seconds into minutes and seconds.
33. Use `divmod()` to convert a total number of days into weeks and remaining days.
34. Use `divmod()` to calculate how many complete groups of a given size can be made and how many items remain.
35. Use `isinstance()` to check whether a value is an integer, float, string, or list.
36. Write a function that accepts a value and returns whether it is an integer or float, while excluding Boolean values.

### E. Practical data-processing tasks

37. Given a list of product prices, calculate the total, average, minimum, and maximum price.
38. Given a list of marks, create separate lists of passing and failing marks.
39. Given a list of prices, apply a 15% discount to every price using `map()`.
40. Given a list of numbers, create a list containing the squares of only the even numbers.
41. Given a list of student dictionaries, find the student with the highest marks using `max()` and `key`.
42. Given a list of employee dictionaries, sort employees by salary in descending order.
43. Given a list of words, find the shortest and longest word using `min()` and `max()` with `key=len`.
44. Given a list of ages, check whether all ages are within a valid range.
45. Given a list of transaction amounts, determine whether any transaction is negative.
46. Given a list of numeric strings, convert them to integers and calculate their total.
47. Given a list of scores, find the top three scores without modifying the original list.
48. Given a list of temperatures, calculate the average and identify the highest and lowest temperatures.
49. Given two lists of numbers of equal length, use `map()` to calculate the difference between corresponding elements.
50. Given a list of values of mixed types, use `filter()` and `isinstance()` to select only strings.

---

## 23. Interview and Revision Questions

1. What are built-in functions in Python?
2. Do built-in functions require importing a module?
3. What is the return value of `len()`?
4. Can `len()` be used with a dictionary?
5. What does `sum()` return for an empty list?
6. What is the purpose of the `start` argument in `sum()`?
7. What is the difference between `min()` and `max()`?
8. How do `key` and `reverse` work in `sorted()`?
9. What is the difference between `sorted()` and `list.sort()`?
10. Does `sorted()` modify the original iterable?
11. What does `reversed()` return?
12. What is the difference between `reversed()` and slicing with `[::-1]`?
13. What does `any()` check?
14. What does `all()` check?
15. What do `any([])` and `all([])` return?
16. What is short-circuit evaluation in `any()` and `all()`?
17. What is the purpose of `map()`?
18. What does `map()` return in Python 3?
19. What is the purpose of `filter()`?
20. What does `filter()` return?
21. What is the difference between `map()` and `filter()`?
22. How can `map()` work with multiple iterables?
23. What happens when iterables passed to `map()` have different lengths?
24. What happens when a map or filter iterator is consumed?
25. What is the difference between `abs()` and `round()`?
26. What does the second argument of `round()` represent?
27. What is round-half-to-even behavior?
28. What does `divmod()` return?
29. How is `divmod(a, b)` related to `a // b` and `a % b`?
30. What does `isinstance()` check?
31. What is the difference between `isinstance()` and `type()`?
32. Why does `isinstance(True, int)` return `True`?
33. How can `min()` and `max()` be used with dictionaries or objects?
34. When would you choose a comprehension instead of `map()` or `filter()`?
35. Why should empty collections be checked before calculating an average?

---

## 24. Quick Summary

Python's built-in functions make common programming and data-processing operations easier.

- `len()` counts the number of items.
- `sum()` calculates a total.
- `min()` and `max()` find the smallest and largest items.
- `sorted()` returns a new sorted list.
- `reversed()` provides an iterator in reverse order.
- `any()` checks whether at least one item is truthy.
- `all()` checks whether every item is truthy.
- `map()` transforms items using a function.
- `filter()` selects items based on a condition.
- `abs()` returns an absolute value.
- `round()` rounds a numeric value.
- `divmod()` returns quotient and remainder together.
- `isinstance()` checks whether an object is an instance of a type or class.

The main goal is not just to memorize these functions, but to understand when and how to combine them to process data clearly and efficiently.
