# Day 07 — Lists

## 2. What Is a List?

A **list** is an ordered, mutable collection of elements in Python.

- **Ordered:** Elements retain their position.
- **Mutable:** Elements can be changed, added or removed.
- **Allows duplicates:** The same value can appear multiple times.
- **Allows mixed types:** A list can contain integers, strings, floats, booleans and other lists.

```python
marks = [85, 90, 78, 92, 88]
student = ["Amit", 21, 8.5, True]

print(marks)
print(student)
```

Lists are useful when you need to store and process multiple related values as one collection.

## 3. Creating Lists

### 3.1 Using Square Brackets

```python
numbers = [10, 20, 30, 40]
names = ["Asha", "Ravi", "Neha"]
prices = [99.50, 120.00, 75.25]
mixed = [10, "Python", 3.5, True]
```

### 3.2 Creating an Empty List

```python
items = []
another_items = list()

print(type(items))  # <class 'list'>
```

An empty list is useful when you plan to collect values later:

```python
expenses = []
expenses.append(150)
expenses.append(250)
print(expenses)  # [150, 250]
```

### 3.3 Using the `list()` Constructor

`list()` converts an iterable into a list.

```python
letters = list("Python")
print(letters)  # ['P', 'y', 't', 'h', 'o', 'n']

numbers = list(range(1, 6))
print(numbers)  # [1, 2, 3, 4, 5]
```

Passing a dictionary to `list()` produces a list of its keys:

```python
student = {"name": "Asha", "age": 20}
print(list(student))  # ['name', 'age']
```

### 3.4 Repeating Values

The repetition operator `*` repeats a list:

```python
zeros = [0] * 5
print(zeros)  # [0, 0, 0, 0, 0]
```

Be careful when repeating a list containing a mutable nested object. Repetition copies references to the same inner object.

```python
rows = [[]] * 3
rows[0].append(10)
print(rows)  # [[10], [10], [10]]
```

For independent inner lists, use a comprehension:

```python
rows = [[] for _ in range(3)]
rows[0].append(10)
print(rows)  # [[10], [], []]
```

---

## 4. List Length and Indexing

### 4.1 `len()`

Use `len()` to get the number of elements.

```python
languages = ["Python", "Java", "C++"]
print(len(languages))  # 3
```

Syntax: `len(iterable)`

- Argument: An iterable such as a list.
- Returns: An integer representing the number of elements.
- Does not modify the list.

### 4.2 Positive Indexing

Python uses zero-based indexing.

```python
fruits = ["Apple", "Banana", "Mango", "Orange"]

print(fruits[0])  # Apple
print(fruits[1])  # Banana
print(fruits[3])  # Orange
```

| Element | Apple | Banana | Mango | Orange |
|---|---:|---:|---:|---:|
| Positive index | 0 | 1 | 2 | 3 |

### 4.3 Negative Indexing

Negative indexes count from the end.

| Element | Apple | Banana | Mango | Orange |
|---|---:|---:|---:|---:|
| Negative index | -4 | -3 | -2 | -1 |

```python
print(fruits[-1])  # Orange
print(fruits[-2])  # Mango
```

### 4.4 Index Errors

An index must refer to an existing element.

```python
numbers = [10, 20, 30]
print(numbers[5])  # IndexError
```

Valid indexes are `0`, `1`, `2`, `-1`, `-2` and `-3`. You can check the length before accessing a position:

```python
index = 5
if index < len(numbers):
    print(numbers[index])
else:
    print("Index does not exist")
```

For user-provided indexes, also check that the index is not negative when negative indexes are not intended.

---

## 5. Updating List Elements

Lists are mutable. Assign a new value to an existing index:

```python
marks = [75, 80, 85, 90]
marks[1] = 95
print(marks)  # [75, 95, 85, 90]
```

You can update a slice:

```python
numbers = [10, 20, 30, 40, 50]
numbers[1:3] = [200, 300]
print(numbers)  # [10, 200, 300, 40, 50]
```

Slice assignment can change the list's length:

```python
numbers = [10, 20, 30, 40]
numbers[1:3] = [99]
print(numbers)  # [10, 99, 40]
```

---

## 6. List Slicing

Slicing extracts a portion of a list. It creates a new list and does not change the original list.

### 6.1 Syntax

```python
list_name[start:stop:step]
```

| Part | Meaning |
|---|---|
| `start` | Index where slicing begins; included |
| `stop` | Index where slicing ends; excluded |
| `step` | Distance between selected indexes |

### 6.2 Examples

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])  # [20, 30, 40]
print(numbers[:3])   # [10, 20, 30]
print(numbers[2:])   # [30, 40, 50, 60]
print(numbers[:])    # A shallow copy of the list
```

### 6.3 Slicing with a Step

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[::2])   # [10, 30, 50]
print(numbers[1::2])  # [20, 40, 60]
```

### 6.4 Reversing with Slicing

A step of `-1` traverses the list backwards:

```python
numbers = [10, 20, 30, 40]
print(numbers[::-1])  # [40, 30, 20, 10]
```

This creates a reversed copy; it does not modify `numbers`.

### 6.5 Indexing vs. Slicing

- Direct indexing outside the valid range raises `IndexError`.
- Slicing adjusts out-of-range boundaries and normally does not raise `IndexError`.

```python
numbers = [10, 20, 30]
print(numbers[0:10])  # [10, 20, 30]
```

---

## 7. Iterating Through Lists

Iteration means visiting each element in a collection.

### 7.1 Using a `for` Loop

```python
fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)
```

This is usually the simplest way to process every element.

### 7.2 Using Indexes with `range()` and `len()`

```python
fruits = ["Apple", "Banana", "Mango"]

for index in range(len(fruits)):
    print(index, fruits[index])
```

Use this when you need the index and want to access or update an element by position.

### 7.3 Using `enumerate()`

`enumerate()` provides an index and value during iteration.

```python
fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)
```

Choose a starting index:

```python
for number, fruit in enumerate(fruits, start=1):
    print(number, fruit)
```

`enumerate(iterable, start=0)` returns an enumerate iterator that yields index-value pairs.

### 7.4 Using a `while` Loop

```python
numbers = [10, 20, 30]
index = 0

while index < len(numbers):
    print(numbers[index])
    index += 1
```

Remember to update the index; otherwise, the condition may remain true indefinitely.

### 7.5 Calculating a Total While Iterating

```python
expenses = [120, 250, 80, 150]
total = 0

for expense in expenses:
    total += expense

print("Total:", total)  # 600
```

Python also provides `sum()`:

```python
print(sum(expenses))  # 600
```

---

## 8. Adding Elements to a List

### 8.1 `append()`

Adds one object to the end of the list.

Syntax: `list_name.append(element)`

- Argument: One object to add.
- Returns: `None`.
- Modifies: The original list.

```python
numbers = [10, 20, 30]
result = numbers.append(40)

print(numbers)  # [10, 20, 30, 40]
print(result)   # None
```

Appending a list adds it as one nested element:

```python
numbers = [10, 20, 30]
numbers.append([40, 50])
print(numbers)  # [10, 20, 30, [40, 50]]
```

### 8.2 `extend()`

Adds each element from an iterable to the end.

Syntax: `list_name.extend(iterable)`

- Argument: An iterable such as a list, tuple, set or string.
- Returns: `None`.
- Modifies: The original list.

```python
numbers = [10, 20, 30]
numbers.extend([40, 50])
print(numbers)  # [10, 20, 30, 40, 50]
```

A string is iterable too:

```python
letters = ["A", "B"]
letters.extend("CD")
print(letters)  # ['A', 'B', 'C', 'D']
```

### 8.3 `insert()`

Inserts one element at a specified position.

Syntax: `list_name.insert(index, element)`

- Arguments: Insertion index and object to insert.
- Returns: `None`.
- Modifies: The original list.
- Existing elements at and after the insertion position shift right.

```python
fruits = ["Apple", "Mango"]
fruits.insert(1, "Banana")
print(fruits)  # ['Apple', 'Banana', 'Mango']
```

An index greater than the list length inserts at the end. A negative index is interpreted relative to the end.

### 8.4 Comparison

| Method | Purpose | Example result |
|---|---|---|
| `append(x)` | Adds `x` as one element at the end | `[1, 2, [3, 4]]` |
| `extend(iterable)` | Adds each item from an iterable | `[1, 2, 3, 4]` |
| `insert(i, x)` | Adds `x` at a chosen position | `[1, 9, 2]` |

```python
a = [1, 2]
a.append([3, 4])
print(a)  # [1, 2, [3, 4]]

b = [1, 2]
b.extend([3, 4])
print(b)  # [1, 2, 3, 4]

c = [1, 2]
c.insert(1, 9)
print(c)  # [1, 9, 2]
```

---

## 9. Removing Elements from a List

### 9.1 `remove()`

Removes the first matching value.

Syntax: `list_name.remove(value)`

- Argument: The value to remove.
- Returns: `None`.
- Modifies: The original list.
- Raises `ValueError` if the value is absent.

```python
numbers = [10, 20, 30, 20]
numbers.remove(20)
print(numbers)  # [10, 30, 20]
```

Only the first occurrence is removed. To avoid an error when the value may be absent:

```python
if 50 in numbers:
    numbers.remove(50)
```

### 9.2 `pop()`

Removes and returns an element by index.

Syntax: `list_name.pop(index)`

- Argument: Optional index; if omitted, the last element is removed.
- Returns: The removed element.
- Modifies: The original list.
- Raises `IndexError` if the list is empty or the index is invalid.

```python
numbers = [10, 20, 30, 40]
removed = numbers.pop()

print(removed)  # 40
print(numbers)  # [10, 20, 30]
```

Remove an element at a specific index:

```python
numbers = [10, 20, 30, 40]
removed = numbers.pop(1)

print(removed)  # 20
print(numbers)  # [10, 30, 40]
```

### 9.3 `del` Statement

`del` deletes an element or slice by index.

```python
numbers = [10, 20, 30, 40]
del numbers[1]
print(numbers)  # [10, 30, 40]

del numbers[0:2]
print(numbers)  # [40]
```

`del` is a statement, not a list method. It does not return the deleted element.

### 9.4 `clear()`

Removes all elements while keeping the list object.

```python
numbers = [10, 20, 30]
numbers.clear()
print(numbers)  # []
```

### 9.5 Comparison

| Operation | Selects by | Returns removed value? | Typical use |
|---|---|---:|---|
| `remove(value)` | Value | No | Remove a known value |
| `pop(index)` | Index; last by default | Yes | Remove and use an element |
| `del list[index]` | Index or slice | No | Delete by position or range |
| `clear()` | Entire list | No | Empty the list |

---

## 10. Sorting Lists

### 10.1 `sort()`

`sort()` sorts a list in place, meaning it modifies the original list.

Syntax:

```python
list_name.sort(key=None, reverse=False)
```

Parameters:
- `key`: Optional function used to extract a comparison key from each element.
- `reverse`: `False` (default) sorts ascending; `True` sorts descending.

Returns: `None`.

```python
numbers = [50, 10, 40, 20, 30]
result = numbers.sort()

print(numbers)  # [10, 20, 30, 40, 50]
print(result)   # None
```

Descending order:

```python
numbers = [50, 10, 40, 20, 30]
numbers.sort(reverse=True)
print(numbers)  # [50, 40, 30, 20, 10]
```

### 10.2 Sorting Strings

```python
names = ["Ravi", "Amit", "Neha", "Kiran"]
names.sort()
print(names)
```

String sorting is based on Unicode code points, so uppercase and lowercase characters can affect ordering. For case-insensitive sorting:

```python
names = ["ravi", "Amit", "neha", "Kiran"]
names.sort(key=str.casefold)
print(names)
```

### 10.3 Sorting with `key`

The `key` parameter accepts a function that receives each element and returns the value used for sorting.

```python
words = ["Python", "is", "powerful", "and", "popular"]
words.sort(key=len)
print(words)
# ['is', 'and', 'Python', 'popular', 'powerful']
```

### 10.4 `sort()` vs. `sorted()`

`sort()` is a list method. `sorted()` is a built-in function that returns a new sorted list.

```python
numbers = [30, 10, 20]
new_numbers = sorted(numbers)

print(numbers)      # [30, 10, 20]
print(new_numbers)  # [10, 20, 30]
```

| Feature | `list.sort()` | `sorted(iterable)` |
|---|---|---|
| Type | List method | Built-in function |
| Changes original list | Yes | No |
| Returns | `None` | New sorted list |
| Accepts other iterables | No; called on a list | Yes |

Both support `key` and `reverse`.

**Common mistake:** Do not assign the result of `sort()` back to the list.

```python
# Incorrect
numbers = [3, 1, 2]
numbers = numbers.sort()  # numbers becomes None

# Correct
numbers = [3, 1, 2]
numbers.sort()
```

---

## 11. Useful List Operators and Functions

### 11.1 Membership: `in` and `not in`

```python
fruits = ["Apple", "Banana", "Mango"]
print("Apple" in fruits)       # True
print("Orange" not in fruits)  # True
```

### 11.2 Concatenation: `+`

Combines two lists and returns a new list.

```python
a = [1, 2]
b = [3, 4]
combined = a + b
print(combined)  # [1, 2, 3, 4]
```

### 11.3 Repetition: `*`

```python
values = [1, 2] * 3
print(values)  # [1, 2, 1, 2, 1, 2]
```

### 11.4 Common Built-in Functions

| Function | Purpose | Example |
|---|---|---|
| `len(list)` | Number of elements | `len([1, 2, 3])` → `3` |
| `sum(list)` | Sum of numeric elements | `sum([10, 20])` → `30` |
| `min(list)` | Smallest element | `min([5, 2, 8])` → `2` |
| `max(list)` | Largest element | `max([5, 2, 8])` → `8` |
| `sorted(list)` | Returns a sorted list | `sorted([3, 1])` → `[1, 3]` |
| `any(list)` | `True` if any element is truthy | `any([0, 1])` → `True` |
| `all(list)` | `True` if every element is truthy | `all([1, 2])` → `True` |

`sum()`, `min()` and `max()` are commonly used with numeric lists. `min()` and `max()` on an empty list raise `ValueError`. `sum()` returns `0` for an empty list.

---

## 12. Nested Lists

A nested list is a list containing one or more lists. Nested lists are useful for tables, matrices, grids and grouped data.

### 12.1 Creating a Nested List

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

| Row | Column 0 | Column 1 | Column 2 |
|---|---:|---:|---:|
| 0 | 1 | 2 | 3 |
| 1 | 4 | 5 | 6 |
| 2 | 7 | 8 | 9 |

### 12.2 Accessing Nested Elements

The first index selects an inner list; the second selects an element inside it.

```python
print(matrix[0])     # [1, 2, 3]
print(matrix[0][1])  # 2
print(matrix[2][2])  # 9
```

### 12.3 Updating Nested Elements

```python
matrix = [[1, 2, 3], [4, 5, 6]]
matrix[1][0] = 99
print(matrix)  # [[1, 2, 3], [99, 5, 6]]
```

### 12.4 Iterating Through Nested Lists

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for value in row:
        print(value, end=" ")
    print()
```

Output:

```text
1 2 3
4 5 6
7 8 9
```

### 12.5 Calculating Row Totals

```python
marks = [
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 100]
]

for student_number, student_marks in enumerate(marks, start=1):
    print("Student", student_number, "total:", sum(student_marks))
```

### 12.6 Keep Rows Independent

Avoid creating a grid using `[[]] * number_of_rows` when you intend to modify rows independently.

```python
grid = [[0] * 3] * 2
grid[0][0] = 9
print(grid)  # [[9, 0, 0], [9, 0, 0]]
```

Both outer positions refer to the same inner list. Use a comprehension instead:

```python
grid = [[0 for _ in range(3)] for _ in range(2)]
grid[0][0] = 9
print(grid)  # [[9, 0, 0], [0, 0, 0]]
```

---

## 13. List Aliasing and Copying

### 13.1 Assignment Creates Another Reference

```python
original = [10, 20, 30]
copy_list = original

copy_list[0] = 99
print(original)  # [99, 20, 30]
```

Both names refer to the same list object. No new list was created.

### 13.2 Shallow Copy with `copy()`

```python
original = [10, 20, 30]
copy_list = original.copy()

copy_list[0] = 99
print(original)   # [10, 20, 30]
print(copy_list)  # [99, 20, 30]
```

Slicing also creates a shallow copy:

```python
copy_list = original[:]
```

### 13.3 What Does Shallow Copy Mean?

A shallow copy creates a new outer list, but nested mutable objects inside it are still shared.

```python
original = [[1, 2], [3, 4]]
copied = original.copy()

copied[0][0] = 99
print(original)  # [[99, 2], [3, 4]]
```

For independent copies of nested structures, use `deepcopy()` from the `copy` module:

```python
import copy

original = [[1, 2], [3, 4]]
copied = copy.deepcopy(original)
copied[0][0] = 99

print(original)  # [[1, 2], [3, 4]]
print(copied)    # [[99, 2], [3, 4]]
```

Deep copying is useful when nested mutable objects must be independent. It is not necessary for every list copy.

---

## 14. Practical Application — Expense List Analyzer

### 14.1 Problem Statement

Create a program that stores expenses in a list and calculates:
1. Total expense.
2. Average expense.
3. Minimum expense.
4. Maximum expense.

Example:

```python
expenses = [120, 250, 80, 150, 300]
```

### 14.2 Understand the Calculations

- **Total:** Add all expense values.
- **Average:** Divide the total by the number of expenses.
- **Minimum:** Find the smallest expense.
- **Maximum:** Find the largest expense.

Check that the list is not empty before calculating the average, minimum or maximum.

### 14.3 Suggested Program Structure

1. Create an empty list named `expenses`.
2. Ask how many expenses the user wants to enter.
3. Use a loop to accept each expense.
4. Convert each input to a numeric type, such as `float`.
5. Add each expense using `append()`.
6. Check whether the list contains values.
7. Calculate total, average, minimum and maximum.
8. Display the results clearly.

### 14.4 Example Implementation

Try implementing the program yourself before referring to this example.

```python
expenses = []

count = int(input("How many expenses do you want to enter? "))

for i in range(count):
    amount = float(input(f"Enter expense {i + 1}: "))
    expenses.append(amount)

if len(expenses) > 0:
    total = sum(expenses)
    average = total / len(expenses)
    minimum = min(expenses)
    maximum = max(expenses)

    print("\\nExpense Summary")
    print("Expenses:", expenses)
    print(f"Total:   ₹{total:.2f}")
    print(f"Average: ₹{average:.2f}")
    print(f"Minimum: ₹{minimum:.2f}")
    print(f"Maximum: ₹{maximum:.2f}")
else:
    print("No expenses were entered.")
```

### 14.5 Sample Run

```text
How many expenses do you want to enter? 5
Enter expense 1: 120
Enter expense 2: 250
Enter expense 3: 80
Enter expense 4: 150
Enter expense 5: 300

Expense Summary
Expenses: [120.0, 250.0, 80.0, 150.0, 300.0]
Total:   ₹900.00
Average: ₹180.00
Minimum: ₹80.00
Maximum: ₹300.00
```

### 14.6 Improvements to Try

- Reject negative expense amounts.
- Allow the user to add more expenses after the first entry.
- Display expenses in ascending or descending order.
- Allow the user to remove an expense.
- Display each expense with a serial number using `enumerate()`.
- Show the highest three expenses.
- Categorize expenses using a nested list, such as `[category, amount]`.

---

## 15. Common Mistakes and Best Practices

### Mistake 1: Using an Invalid Index

```python
numbers = [10, 20, 30]
print(numbers[3])  # IndexError
```

Remember that indexing starts at `0`. The last element is at `len(numbers) - 1`, or `numbers[-1]` for a non-empty list.

### Mistake 2: Confusing `append()` and `extend()`

```python
numbers = [1, 2]
numbers.append([3, 4])
print(numbers)  # [1, 2, [3, 4]]
```

Use `extend()` when you want to add the individual elements:

```python
numbers = [1, 2]
numbers.extend([3, 4])
print(numbers)  # [1, 2, 3, 4]
```

### Mistake 3: Expecting `remove()` to Delete Every Match

```python
numbers = [1, 2, 2, 3]
numbers.remove(2)
print(numbers)  # [1, 2, 3]
```

`remove()` deletes only the first matching value.

### Mistake 4: Assigning the Result of `append()` or `sort()`

These methods modify the list and return `None`.

```python
# Incorrect
numbers = [3, 1, 2]
numbers = numbers.sort()

# Correct
numbers = [3, 1, 2]
numbers.sort()
```

### Mistake 5: Calculating an Average of an Empty List

```python
expenses = []
average = sum(expenses) / len(expenses)  # ZeroDivisionError
```

Check first:

```python
if expenses:
    average = sum(expenses) / len(expenses)
else:
    print("No expenses available.")
```

### Mistake 6: Modifying a List While Iterating Over It

Removing elements from a list while iterating directly over it can cause elements to be skipped.

Risky pattern:

```python
numbers = [1, 2, 2, 3, 2]

for number in numbers:
    if number == 2:
        numbers.remove(number)
```

A safer approach is to build a new list:

```python
numbers = [1, 2, 2, 3, 2]
numbers = [number for number in numbers if number != 2]
print(numbers)  # [1, 3]
```

### Best Practices

- Use descriptive names such as `expenses`, `student_marks` and `product_prices`.
- Use `for item in my_list` when you only need values.
- Use `enumerate()` when you need indexes and values.
- Check for an empty list before using `min()`, `max()` or dividing by `len()`.
- Choose `append()`, `extend()` and `insert()` according to the intended operation.
- Use `sort()` to modify the existing list and `sorted()` when you need a new sorted list.
- Avoid unnecessary nested lists and complicated indexing.
- Do not modify a list while iterating over it unless you understand the consequences.

---

## 16. Independent Practice Questions

Create your solutions in `practice.py`. Write the programs yourself before looking for solutions. Use functions only if you are comfortable with them; functions will be covered in a later lesson.

### Level 1 — List Basics

1. Create a list of five integer values and print the complete list.
2. Create a list of five programming languages and print its length.
3. Create a list containing an integer, float, string and boolean.
4. Print the first, third and last elements of a list.
5. Print the elements of a list using negative indexing.
6. Update the second element of a list.
7. Create a list of ten numbers and print its first five elements using slicing.
8. Print every second element of a list.
9. Reverse a list using slicing.
10. Check whether a given value exists in a list using `in`.

### Level 2 — Adding and Removing Elements

11. Create an empty list and add five numbers using `append()`.
12. Add all elements of one list to another using `extend()`.
13. Insert a new element at the beginning of a list.
14. Insert an element at a user-specified index.
15. Remove a particular value using `remove()`.
16. Remove the last element using `pop()` and display the removed value.
17. Ask the user for an index and remove the element at that index.
18. Remove all elements from a list using `clear()`.
19. Create a list with duplicate values and remove one occurrence of a chosen value.
20. Build a menu-driven program that lets a user add, remove and display items in a shopping list.

### Level 3 — Iteration and Calculations

21. Print every element of a list using a `for` loop.
22. Print each list element with its index using `enumerate()`.
23. Calculate the sum of all numbers without using `sum()`.
24. Count how many even and odd numbers are present in a list.
25. Find the largest and smallest numbers without using `max()` or `min()`.
26. Count how many times a user-provided value appears in a list.
27. Create a new list containing only positive numbers from an existing list.
28. Create a new list containing only numbers divisible by both 2 and 3.
29. Calculate the average of a list of numbers, handling an empty list safely.
30. Find the second-largest distinct number in a list.

### Level 4 — Sorting and Nested Lists

31. Sort a list in ascending order using `sort()`.
32. Sort a list in descending order.
33. Use `sorted()` to create a sorted copy while keeping the original unchanged.
34. Sort a list of words by their length.
35. Create a nested list representing three students and their marks in three subjects.
36. Print the marks of the second student.
37. Calculate the total marks for each student in a nested list.
38. Find the sum of all values in a two-dimensional list.
39. Create a 3 × 3 matrix and print it row by row.
40. Update a particular element in a nested list.

### Level 5 — Mini Challenges

41. **Expense Analyzer:** Accept multiple expenses and calculate total, average, minimum and maximum.
42. **Shopping List:** Allow a user to add products, remove products and view the current list.
43. **Duplicate Finder:** Display all values that occur more than once in a list.
44. **List Rotation:** Rotate a list to the right by `k` positions.
45. **Merge and Sort:** Accept two lists, combine them and display the sorted result.
46. **Common Elements:** Find the elements present in both lists without displaying duplicates in the result.
47. **Frequency Counter:** Count the frequency of every distinct element in a list.
48. **Student Marks Analyzer:** Store marks for multiple students and display each student's total and average.
49. **Top Three Values:** Find the three largest distinct numbers in a list.
50. **Expense Categories:** Store expense categories and amounts in a nested list, then calculate the total for each category.

---

## 17. Interview and Revision Questions

1. What is a list in Python?
2. What are the main characteristics of a list?
3. Are Python lists mutable or immutable?
4. Can a list contain duplicate values?
5. Can a list contain elements of different data types?
6. What is zero-based indexing?
7. What is negative indexing?
8. What is list slicing?
9. What is the difference between indexing and slicing?
10. Does slicing modify the original list?
11. What is the difference between `append()` and `extend()`?
12. What is the purpose of `insert()`?
13. What is the difference between `remove()` and `pop()`?
14. What happens when `remove()` is called with a value that does not exist?
15. What happens when `pop()` is called on an empty list?
16. What is the purpose of the `del` statement?
17. What does `clear()` do?
18. What is the difference between `sort()` and `sorted()`?
19. What does the `reverse` parameter of `sort()` do?
20. What is the purpose of the `key` parameter in sorting?
21. What does `enumerate()` provide during iteration?
22. What is a nested list?
23. How do you access an element inside a nested list?
24. What is the difference between `list_a = list_b` and `list_a = list_b.copy()`?
25. What is a shallow copy?
26. Why can `[[]] * 3` produce unexpected behavior?
27. How can you safely calculate the average of a list?
28. What is the time complexity of accessing a list element by index?
29. Why should you be careful when removing items while iterating over a list?
30. When would you choose a list instead of a tuple?

---

## 18. Quick Revision Summary

| Concept | Key point |
|---|---|
| List | Ordered, mutable collection |
| Creation | `items = [10, 20, 30]` |
| Empty list | `items = []` or `list()` |
| Length | `len(items)` |
| Positive indexing | Starts at `0` |
| Negative indexing | Starts at `-1` from the end |
| Slicing | `items[start:stop:step]` |
| Iteration | `for item in items:` |
| Index and value | `enumerate(items)` |
| Add one element | `append(value)` |
| Add multiple elements | `extend(iterable)` |
| Insert at position | `insert(index, value)` |
| Remove by value | `remove(value)` |
| Remove and return | `pop(index)` |
| Delete by index or slice | `del items[index]` |
| Remove everything | `clear()` |
| Sort in place | `items.sort()` |
| Get sorted copy | `sorted(items)` |
| Nested list | A list containing other lists |
| Shallow copy | `items.copy()` or `items[:]` |

### Important Method Return Values

| Method | Modifies original list? | Return value |
|---|---:|---|
| `append()` | Yes | `None` |
| `extend()` | Yes | `None` |
| `insert()` | Yes | `None` |
| `remove()` | Yes | `None` |
| `pop()` | Yes | Removed element |
| `sort()` | Yes | `None` |
| `copy()` | No | New shallow copy |
| `clear()` | Yes | `None` |
