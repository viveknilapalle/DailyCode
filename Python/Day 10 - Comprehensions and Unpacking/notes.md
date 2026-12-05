# Day 10 — Comprehensions and Unpacking

## 2. What Are Comprehensions?

A **comprehension** is a concise way to create a new collection from an iterable, optionally transforming or filtering its elements.

Using a regular loop to create a list of squares:

```python
numbers = [1, 2, 3, 4, 5]
squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)
# [1, 4, 9, 16, 25]
```

Using a list comprehension:

```python
numbers = [1, 2, 3, 4, 5]
squares = [number ** 2 for number in numbers]

print(squares)
# [1, 4, 9, 16, 25]
```

### 2.1 General Structure

```python
[expression for item in iterable if condition]
```

- `expression`: The value to place in the new collection.
- `item`: The current element from the iterable.
- `iterable`: The source collection or iterable.
- `condition`: Optional filter deciding whether the current item is included.

The condition is optional. Without it, every item is processed.

### 2.2 Why Use Comprehensions?

- They can make simple transformations concise.
- They show the relationship between input and output clearly.
- They avoid manually creating an empty collection and calling `append()` or `add()`.
- They support filtering and transformation in one expression.

**Important:** A comprehension is not automatically better. If the logic is long, deeply nested, or difficult to read, use a normal loop.

---

## 3. List Comprehensions

A **list comprehension** creates a new list by processing items from an iterable.

### 3.1 Basic Syntax

```python
new_list = [expression for item in iterable]
```

```python
numbers = [1, 2, 3, 4, 5]
doubled = [number * 2 for number in numbers]

print(doubled)
# [2, 4, 6, 8, 10]
```

### 3.2 Transforming Strings

```python
names = ["aarav", "riya", "kabir"]
capitalized_names = [name.capitalize() for name in names]

print(capitalized_names)
# ['Aarav', 'Riya', 'Kabir']
```

### 3.3 Filtering with an `if` Condition

```python
new_list = [expression for item in iterable if condition]
```

Example — select even numbers:

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)
# [2, 4, 6, 8]
```

The condition determines whether an item is included. It does not determine the output value.

### 3.4 Filtering and Transforming Together

```python
numbers = [1, 2, 3, 4, 5, 6]

squares_of_even = [
    number ** 2
    for number in numbers
    if number % 2 == 0
]

print(squares_of_even)
# [4, 16, 36]
```

Read it as: for each number in `numbers`, include its square only if the number is even.

### 3.5 Conditional Expression in the Output

A conditional expression can choose the output value for every item.

```python
new_list = [
    value_if_true if condition else value_if_false
    for item in iterable
]
```

Example:

```python
numbers = [1, 2, 3, 4, 5]

labels = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print(labels)
# ['Odd', 'Even', 'Odd', 'Even', 'Odd']
```

**Important difference:**

Filter items:

```python
[number for number in numbers if number % 2 == 0]
```

Transform every item conditionally:

```python
["Even" if number % 2 == 0 else "Odd" for number in numbers]
```

The first excludes items that do not meet the condition. The second keeps every item but changes its output value.

### 3.6 Using Functions in a Comprehension

```python
def calculate_square(number):
    return number ** 2

numbers = [2, 4, 6]
squares = [calculate_square(number) for number in numbers]

print(squares)
# [4, 16, 36]
```

### 3.7 Nested List Comprehensions

A comprehension can contain multiple `for` clauses.

```python
pairs = [
    (x, y)
    for x in [1, 2, 3]
    for y in ["A", "B"]
]

print(pairs)
# [(1, 'A'), (1, 'B'), (2, 'A'), (2, 'B'), (3, 'A'), (3, 'B')]
```

The order is equivalent to nested loops:

```python
pairs = []

for x in [1, 2, 3]:
    for y in ["A", "B"]:
        pairs.append((x, y))
```

### 3.8 Flattening a Nested List

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flat = [number for row in matrix for number in row]

print(flat)
# [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

### 3.9 Practical Examples

Convert Celsius temperatures to Fahrenheit:

```python
celsius = [0, 10, 20, 30, 40]
fahrenheit = [(temperature * 9 / 5) + 32
              for temperature in celsius]
```

Extract words longer than five characters:

```python
words = ["python", "is", "easy", "to", "learn"]
long_words = [word for word in words if len(word) > 5]

print(long_words)
# ['python']
```

Remove empty strings:

```python
values = ["Python", "", "SQL", "", "Statistics"]
cleaned = [value for value in values if value != ""]
```

---

## 4. Set Comprehensions

A **set comprehension** creates a set from an iterable. It uses braces and produces unique elements.

### 4.1 Syntax

```python
new_set = {expression for item in iterable}
```

```python
numbers = [1, 2, 2, 3, 3, 4, 5, 5]
unique_squares = {number ** 2 for number in numbers}

print(unique_squares)
# {1, 4, 9, 16, 25}
```

Duplicate results are automatically removed.

### 4.2 Set Comprehension with a Condition

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_squares = {
    number ** 2
    for number in numbers
    if number % 2 == 0
}

print(even_squares)
# {4, 16, 36, 64}
```

### 4.3 Extract Unique Characters

```python
word = "programming"
unique_characters = {character for character in word}

print(unique_characters)
```

The order of elements in a set is not guaranteed. Do not rely on the displayed order.

### 4.4 List Versus Set Comprehension

```python
numbers = [1, 2, 2, 3]

as_list = [number for number in numbers]
as_set = {number for number in numbers}

print(as_list)  # [1, 2, 2, 3]
print(as_set)   # {1, 2, 3}
```

Choose a list when order and duplicates matter. Choose a set when uniqueness and set operations matter.

---

## 5. Dictionary Comprehensions

A **dictionary comprehension** creates a dictionary from an iterable using an expression for each key and value.

### 5.1 Syntax

```python
new_dictionary = {
    key_expression: value_expression
    for item in iterable
}
```

Example — number and its square:

```python
numbers = [1, 2, 3, 4, 5]
squares = {number: number ** 2 for number in numbers}

print(squares)
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

### 5.2 Dictionary Comprehension with Filtering

```python
numbers = [1, 2, 3, 4, 5, 6]

even_squares = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print(even_squares)
# {2: 4, 4: 16, 6: 36}
```

### 5.3 Transforming an Existing Dictionary

```python
prices = {
    "Keyboard": 1200,
    "Mouse": 600,
    "Monitor": 9000
}

discounted_prices = {
    product: price * 0.9
    for product, price in prices.items()
}
```

### 5.4 Filtering an Existing Dictionary

```python
marks = {
    "Aarav": 85,
    "Riya": 95,
    "Kabir": 42,
    "Meera": 76
}

passed = {
    name: score
    for name, score in marks.items()
    if score >= 50
}

print(passed)
# {'Aarav': 85, 'Riya': 95, 'Meera': 76}
```

### 5.5 Swapping Keys and Values

```python
original = {"Python": 1, "SQL": 2, "Java": 3}

reversed_dictionary = {
    value: key
    for key, value in original.items()
}

print(reversed_dictionary)
# {1: 'Python', 2: 'SQL', 3: 'Java'}
```

This works when the original values are suitable as dictionary keys. If original values repeat, later values overwrite earlier ones in the resulting dictionary.

### 5.6 Creating a Dictionary from Two Lists

```python
subjects = ["Python", "SQL", "Statistics"]
marks = [90, 85, 88]

result = {
    subjects[index]: marks[index]
    for index in range(len(subjects))
}
```

A more convenient approach is `zip()`, covered later:

```python
result = dict(zip(subjects, marks))
```

---

## 6. Generator Expressions — Introduction

A **generator expression** looks similar to a list comprehension but uses parentheses instead of square brackets.

### 6.1 Syntax

```python
generator = (expression for item in iterable)
```

```python
numbers = [1, 2, 3, 4, 5]
squares = (number ** 2 for number in numbers)

print(squares)
# A generator object, not a completed list
```

A generator expression does not immediately create and store all output values. It produces values one at a time when requested.

### 6.2 Getting Values from a Generator

Use `next()` to request the next value:

```python
numbers = [1, 2, 3, 4]
squares = (number ** 2 for number in numbers)

print(next(squares))  # 1
print(next(squares))  # 4
print(next(squares))  # 9
```

After all values have been consumed, calling `next()` again raises `StopIteration`.

### 6.3 Iterating Through a Generator

```python
numbers = [1, 2, 3, 4, 5]
squares = (number ** 2 for number in numbers)

for square in squares:
    print(square)
```

A generator is generally a one-pass iterator. Once its values have been consumed, it does not automatically restart.

### 6.4 List Comprehension Versus Generator Expression

| Feature | List comprehension | Generator expression |
|---|---|---|
| Syntax | `[x * 2 for x in data]` | `(x * 2 for x in data)` |
| Result | List | Generator object |
| Evaluation | Builds all values immediately | Produces values when requested |
| Memory | Stores the resulting list | Usually uses less memory for large output |
| Reuse | Can iterate over the list repeatedly | A consumed generator does not restart |
| Access | Supports indexing and slicing | Does not support list-style indexing |

### 6.5 Using Generators with Built-in Functions

Generator expressions work well with functions such as `sum()`, `min()`, `max()`, and `any()`.

```python
numbers = [1, 2, 3, 4, 5]

total = sum(number ** 2 for number in numbers)
print(total)  # 55

largest_square = max(number ** 2 for number in numbers)
print(largest_square)  # 25
```

### 6.6 When to Use a Generator Expression

Use one when:

- You need to process values one at a time.
- You do not need to store all results.
- You are processing a large iterable.
- You are passing generated values directly to another function.

Use a list comprehension when you need to store the results, access them by index, or iterate over them multiple times.

**Important:** A generator expression is lazy, but the source iterable may already occupy memory. A generator expression over an existing list does not make that original list disappear.

---

## 7. Iterable Unpacking

**Unpacking** assigns elements from an iterable to multiple variables in a single assignment.

### 7.1 Basic Unpacking

```python
student = ("Aarav", 20, "Computer Science")
name, age, course = student

print(name)
print(age)
print(course)
```

The number of variables on the left must match the number of unpacked elements unless starred unpacking is used.

### 7.2 Unpacking a List

```python
colors = ["red", "green", "blue"]
first, second, third = colors

print(first, second, third)
```

Unpacking works with many iterables, including tuples, lists, and strings.

```python
a, b, c = "cat"
print(a, b, c)  # c a t
```

### 7.3 Swapping Variables

```python
a = 10
b = 20

a, b = b, a

print(a)  # 20
print(b)  # 10
```

### 7.4 Extended Unpacking with `*`

The starred target collects remaining values into a list.

```python
numbers = [10, 20, 30, 40, 50]
first, *middle, last = numbers

print(first)   # 10
print(middle)  # [20, 30, 40]
print(last)    # 50
```

The starred variable can appear in different positions:

```python
numbers = [10, 20, 30, 40]

first, *remaining = numbers
print(first)      # 10
print(remaining)  # [20, 30, 40]

*beginning, last = numbers
print(beginning)  # [10, 20, 30]
print(last)       # 40
```

Only one starred target is allowed at a given unpacking level.

### 7.5 Unpacking Nested Structures

```python
student = ("Aarav", (90, 85, 88))

name, (python_marks, sql_marks, statistics_marks) = student

print(name)
print(python_marks, sql_marks, statistics_marks)
```

### 7.6 Ignoring Unwanted Values

Use `_` by convention when a value is intentionally not needed.

```python
student = ("Aarav", 20, "CSE")
name, _, department = student

print(name, department)
```

`_` is an ordinary variable name in Python. It is a convention indicating that the value is being ignored.

### 7.7 Unpacking in a Loop

```python
students = [
    ("Aarav", 90),
    ("Riya", 95),
    ("Kabir", 82)
]

for name, marks in students:
    print(name, marks)
```

Each tuple is unpacked into `name` and `marks` during iteration.

---

## 8. `enumerate()` — Index and Value Together

`enumerate()` adds a counter to an iterable. It is useful when you need both an item's position and its value.

### 8.1 Syntax

```python
enumerate(iterable, start=0)
```

**Arguments:**
- `iterable`: Any iterable object.
- `start`: Optional starting index; defaults to `0`.

**Return value:** An enumerate object, an iterator producing pairs of `(index, value)`.

### 8.2 Basic Example

```python
subjects = ["Python", "SQL", "Statistics"]

for index, subject in enumerate(subjects):
    print(index, subject)
```

Output:

```text
0 Python
1 SQL
2 Statistics
```

### 8.3 Starting from 1

```python
subjects = ["Python", "SQL", "Statistics"]

for number, subject in enumerate(subjects, start=1):
    print(number, subject)
```

Output:

```text
1 Python
2 SQL
3 Statistics
```

### 8.4 Why Use `enumerate()` Instead of `range()`?

Less direct approach:

```python
subjects = ["Python", "SQL", "Statistics"]

for index in range(len(subjects)):
    print(index, subjects[index])
```

Clearer approach:

```python
for index, subject in enumerate(subjects):
    print(index, subject)
```

`enumerate()` directly provides both the index and the current item. It also works with iterables that do not support indexing.

### 8.5 Practical Example — Numbered Tasks

```python
tasks = ["Study Python", "Practice SQL", "Review notes"]

for task_number, task in enumerate(tasks, start=1):
    print(f"{task_number}. {task}")
```

### 8.6 Converting Enumerate Output to a List

```python
names = ["Aarav", "Riya", "Kabir"]
indexed_names = list(enumerate(names, start=1))

print(indexed_names)
# [(1, 'Aarav'), (2, 'Riya'), (3, 'Kabir')]
```

An enumerate object is consumed as it is iterated.

---

## 9. `zip()` — Combining Iterables

`zip()` combines corresponding elements from two or more iterables.

### 9.1 Syntax

```python
zip(*iterables, strict=False)
```

**Arguments:**
- `*iterables`: Two or more iterables to combine. Each contributes one item per output tuple.
- `strict`: Optional Boolean argument available in Python 3.10 and later. When `True`, a length mismatch raises `ValueError` instead of silently stopping at the shortest iterable.

**Return value:** A zip object, an iterator producing tuples.

### 9.2 Basic Example

```python
names = ["Aarav", "Riya", "Kabir"]
marks = [90, 95, 82]

combined = zip(names, marks)

print(list(combined))
# [('Aarav', 90), ('Riya', 95), ('Kabir', 82)]
```

### 9.3 Iterating Through Zipped Values

```python
names = ["Aarav", "Riya", "Kabir"]
marks = [90, 95, 82]

for name, mark in zip(names, marks):
    print(name, mark)
```

### 9.4 Combining Two Lists into a Dictionary

```python
subjects = ["Python", "SQL", "Statistics"]
marks = [90, 85, 88]

marks_dictionary = dict(zip(subjects, marks))

print(marks_dictionary)
# {'Python': 90, 'SQL': 85, 'Statistics': 88}
```

The first iterable supplies dictionary keys, and the second supplies corresponding values.

### 9.5 Unequal Iterable Lengths

By default, `zip()` stops as soon as the shortest iterable is exhausted.

```python
names = ["Aarav", "Riya", "Kabir"]
marks = [90, 95]

print(list(zip(names, marks)))
# [('Aarav', 90), ('Riya', 95)]
```

The unmatched `"Kabir"` is ignored.

If equal lengths are required, use `strict=True`:

```python
# Raises ValueError because the lengths differ:
# list(zip(names, marks, strict=True))
```

`strict=True` is available in Python 3.10 and later.

### 9.6 Zipping More Than Two Iterables

```python
names = ["Aarav", "Riya"]
ages = [20, 19]
cities = ["Pune", "Mumbai"]

for name, age, city in zip(names, ages, cities):
    print(name, age, city)
```

### 9.7 Unzipping with `zip(*)`

The unpacking operator `*` can be used with `zip()` to separate paired values.

```python
pairs = [
    ("Aarav", 90),
    ("Riya", 95),
    ("Kabir", 82)
]

names, marks = zip(*pairs)

print(names)
# ('Aarav', 'Riya', 'Kabir')

print(marks)
# (90, 95, 82)
```

For an empty input, handle the empty case before attempting to unpack the result.

### 9.8 Practical Example — Product and Price

```python
products = ["Keyboard", "Mouse", "Monitor"]
prices = [1200, 600, 9000]

for product, price in zip(products, prices):
    print(f"{product}: Rs. {price}")
```

### 9.9 `zip()` Versus `enumerate()`

| Function | Main purpose | Produced values |
|---|---|---|
| `enumerate(iterable)` | Add an index to each item | `(index, value)` |
| `zip(a, b)` | Pair corresponding items from iterables | `(item_from_a, item_from_b)` |

Use `enumerate()` when you need an index. Use `zip()` when you need to combine corresponding elements from multiple iterables.

---

## 10. Combining the Concepts

### 10.1 Filter and Transform a Collection

```python
numbers = [5, 12, 7, 18, 3, 20, 9]

result = [
    number ** 2
    for number in numbers
    if number > 10
]

print(result)
# [144, 324, 400]
```

This filters numbers greater than 10 and then squares the selected numbers.

### 10.2 Create a Dictionary from Two Lists

```python
students = ["Aarav", "Riya", "Kabir"]
scores = [90, 95, 82]

student_scores = dict(zip(students, scores))
print(student_scores)
```

### 10.3 Filter a Dictionary and Create a New One

```python
scores = {
    "Aarav": 90,
    "Riya": 95,
    "Kabir": 42,
    "Meera": 76
}

passed_students = {
    name: score
    for name, score in scores.items()
    if score >= 50
}

print(passed_students)
```

### 10.4 Use `enumerate()` to Build a Numbered Dictionary

```python
subjects = ["Python", "SQL", "Statistics"]

numbered_subjects = {
    number: subject
    for number, subject in enumerate(subjects, start=1)
}

print(numbered_subjects)
# {1: 'Python', 2: 'SQL', 3: 'Statistics'}
```

### 10.5 Use `zip()` and a Comprehension

```python
names = ["Aarav", "Riya", "Kabir"]
marks = [90, 95, 82]

result = {
    name: mark
    for name, mark in zip(names, marks)
    if mark >= 85
}

print(result)
# {'Aarav': 90, 'Riya': 95}
```

---

## 11. Common Mistakes and Best Practices

### Mistake 1: Confusing Filtering with Conditional Output

Filtering excludes elements:

```python
[number for number in numbers if number > 5]
```

Conditional output keeps every element but chooses its output:

```python
["High" if number > 5 else "Low" for number in numbers]
```

### Mistake 2: Using the Wrong Brackets

```python
list_result = [x * 2 for x in numbers]
set_result = {x * 2 for x in numbers}
generator_result = (x * 2 for x in numbers)
dictionary_result = {x: x * 2 for x in numbers}
```

### Mistake 3: Expecting a Set to Preserve Order

Sets are unordered collections. Do not depend on the order in which elements are displayed or iterated.

### Mistake 4: Writing Overly Complex Comprehensions

Avoid deeply nested or complicated expressions that are difficult to understand. Use regular loops and helper functions when they improve readability.

### Mistake 5: Forgetting Duplicate Dictionary Keys

If a dictionary comprehension generates the same key more than once, the later value replaces the earlier one.

### Mistake 6: Expecting a Generator to Be a List

A generator expression creates a generator object. Use `list(generator)` if you specifically need a list, remembering that conversion consumes the generator.

### Mistake 7: Reusing an Exhausted Generator

A generator is generally consumed once. Create a new generator expression if you need to process the source again.

### Mistake 8: Unpacking the Wrong Number of Values

```python
# a, b = [10, 20, 30]  # ValueError
```

The number of targets must match the number of values unless a starred target collects the remainder.

### Mistake 9: Forgetting That Starred Unpacking Creates a List

```python
first, *middle = [10, 20, 30]
print(middle)  # [20, 30]
```

The starred target receives a list, even when the original iterable is a tuple.

### Mistake 10: Using `range(len(...))` When `enumerate()` Is Clearer

Prefer:

```python
for index, value in enumerate(values):
    print(index, value)
```

### Mistake 11: Assuming `zip()` Uses Every Element

By default, `zip()` stops at the shortest iterable. Use `strict=True` when equal lengths are required and a mismatch should be an error.

### Mistake 12: Forgetting That `zip()` and `enumerate()` Are Iterators

They produce values as they are consumed. Convert them to a list only when you need to store or inspect all pairs at once.

### Best Practices

- Use comprehensions for simple, readable transformations and filtering.
- Keep each comprehension focused on one clear task.
- Prefer a normal loop when the logic involves multiple steps or side effects.
- Use set comprehensions when unique results are required.
- Use dictionary comprehensions when both keys and values are being constructed.
- Use generator expressions when lazy, one-at-a-time processing is useful.
- Use `enumerate()` rather than manually managing an index.
- Use `zip()` to pair corresponding values from multiple iterables.
- Use `zip(..., strict=True)` when unequal lengths indicate invalid input.
- Check whether dictionary keys generated by a comprehension may repeat.

---

## 12. Independent Practice Questions for `practice.py`

Create a `practice.py` file inside your `Day-10` folder. Attempt the questions independently. Focus on understanding the logic and selecting the appropriate tool.

### Level 1 — List Comprehensions

1. Given a list of numbers, create a new list containing the squares of all numbers.
2. Create a list containing the cubes of numbers from 1 to 10.
3. Given a list of numbers, create a list containing only even numbers.
4. Given a list of numbers, create a list containing only odd numbers.
5. Create a list containing the squares of only the even numbers.
6. Convert a list of lowercase names into title-case names.
7. Given a list of words, create a list containing only words longer than five characters.
8. Convert a list of Celsius temperatures into Fahrenheit.
9. Given a list of numbers, create a list labeling each number as `"Even"` or `"Odd"`.
10. Remove empty strings from a list using a comprehension.
11. Given a list of marks, create a list containing only marks greater than or equal to 40.
12. Flatten a two-dimensional list into a one-dimensional list.
13. Generate all pairs between a list of numbers and a list of letters.
14. Extract the first character of every word in a list.
15. Given a list of names, create a new list containing the length of each name.

### Level 2 — Set and Dictionary Comprehensions

16. Create a set of squares from a list containing duplicate numbers.
17. Extract all unique characters from a string using a set comprehension.
18. Create a set containing only even numbers from a list.
19. Create a dictionary mapping numbers from 1 to 10 to their squares.
20. Create a dictionary mapping words to their lengths.
21. Convert all values in a dictionary from rupees to another currency using a fixed conversion rate.
22. Create a new dictionary containing only students who scored at least 50.
23. Create a dictionary that swaps keys and values in an existing dictionary.
24. Create a dictionary from a list of names where each name maps to its uppercase form.
25. Create a dictionary mapping each number to `"Even"` or `"Odd"`.
26. Given a dictionary of product prices, create a new dictionary containing only products above a specified price.
27. Create a dictionary with numbers as keys and their cubes as values, but include only multiples of three.

### Level 3 — Generator Expressions

28. Create a generator expression that produces the squares of numbers from 1 to 10.
29. Use `next()` to retrieve the first three values from a generator.
30. Iterate over a generator and print all its values.
31. Calculate the sum of squares using a generator expression and `sum()`.
32. Find the largest value generated by a generator expression.
33. Demonstrate what happens when you try to consume a generator after it has been exhausted.
34. Compare a list comprehension and a generator expression by inspecting their types and iterating over their values.

### Level 4 — Unpacking and Built-in Iteration Tools

35. Unpack a tuple containing a person's name, age, and city into separate variables.
36. Unpack a list of five numbers into five variables.
37. Swap two variables using unpacking.
38. Use starred unpacking to separate the first item, middle items, and last item from a list.
39. Use starred unpacking to collect all values except the last one.
40. Unpack a nested tuple containing a name and three subject marks.
41. Ignore an unwanted value during unpacking using `_`.
42. Iterate over a list of names using `enumerate()`.
43. Use `enumerate()` with `start=1` to print a numbered list of tasks.
44. Convert the output of `enumerate()` into a list.
45. Combine two lists using `zip()` and display the resulting pairs.
46. Combine three lists using `zip()` and print each grouped record.
47. Use `zip()` to combine a list of subjects and a list of marks into a dictionary.
48. Demonstrate what happens when the iterables passed to `zip()` have different lengths.
49. Use `zip(..., strict=True)` to detect unequal iterable lengths.
50. Unzip a list of pairs into two separate tuples using `zip(*)`.

### Level 5 — Practical Problems

51. **Filter and Transform a Collection:** Given a list of product prices, select prices above a chosen threshold and apply a discount to the selected prices.
52. **Student Result Filter:** Given a dictionary of student names and marks, create a new dictionary containing students who passed.
53. **Word Length Dictionary:** Given a list of words, create a dictionary mapping each word to its length.
54. **Combine Two Lists into a Dictionary:** Given a list of employee names and a list of employee IDs, combine them into a dictionary. Decide how your program should handle unequal lengths.
55. **Subject Marks Register:** Combine subject names and marks into a dictionary, then calculate total and average marks.
56. **Unique Words:** Given a sentence, create a set of unique normalized words.
57. **Numbered To-Do List:** Use `enumerate()` to display tasks with numbering starting from 1.
58. **Product Catalogue:** Use `zip()` to combine product names, prices, and quantities. Create a dictionary containing product details.
59. **Matrix Flattening:** Flatten a nested list using a nested list comprehension.
60. **Data Cleaning:** Given a list of strings, remove empty values, strip surrounding whitespace, and convert the remaining strings to lowercase.
61. **Top Scorers:** Use a dictionary comprehension to create a new dictionary containing students whose marks are above the class average.
62. **Pair Generator:** Create a generator expression that produces pairs from two collections and iterate through it without converting it to a list.

---

## 13. Interview and Revision Questions

1. What is a comprehension in Python?
2. What are the advantages of using comprehensions?
3. What is the syntax of a list comprehension?
4. How do you filter values in a list comprehension?
5. What is the difference between filtering and a conditional expression inside a comprehension?
6. Can a list comprehension contain multiple `for` clauses?
7. How can a nested list be flattened using a comprehension?
8. What is a set comprehension?
9. How does a set comprehension handle duplicate results?
10. What is a dictionary comprehension?
11. What happens if a dictionary comprehension generates the same key more than once?
12. What is the difference between list, set, and dictionary comprehensions?
13. What is a generator expression?
14. How is a generator expression written?
15. What is lazy evaluation?
16. What is the difference between a list comprehension and a generator expression?
17. What happens when a generator is exhausted?
18. What does `next()` do?
19. What is iterable unpacking?
20. What happens if the number of unpacking targets does not match the number of values?
21. What is starred unpacking?
22. What type of object does a starred unpacking target receive?
23. How can two variables be swapped using unpacking?
24. What is the purpose of `_` in unpacking examples?
25. What does `enumerate()` return?
26. What is the default starting index of `enumerate()`?
27. How can you make `enumerate()` start from 1?
28. Why is `enumerate()` often preferable to `range(len(iterable))`?
29. What does `zip()` do?
30. What does `zip()` return?
31. What happens when the iterables passed to `zip()` have different lengths?
32. What does `strict=True` do in `zip()`?
33. How can `zip()` be used to create a dictionary from two lists?
34. What does `zip(*)` do when used with a sequence of pairs?
35. What is the difference between `enumerate()` and `zip()`?
36. When should you prefer a normal loop over a comprehension?

---

## 14. Quick Revision Summary

- A comprehension creates a collection from an iterable in a concise expression.
- List comprehensions use square brackets: `[expression for item in iterable]`.
- Add `if condition` to filter which items are included.
- Use a conditional expression when every item should produce an output, but the output value depends on a condition.
- Set comprehensions use braces: `{expression for item in iterable}`. Duplicate results are removed.
- Dictionary comprehensions use key-value expressions: `{key: value for item in iterable}`.
- Generator expressions use parentheses: `(expression for item in iterable)`.
- Generators produce values lazily and are generally consumed once.
- Unpacking assigns iterable elements to variables.
- Starred unpacking collects remaining values into a list.
- `enumerate(iterable, start=0)` produces index-value pairs.
- `zip(*iterables)` produces tuples containing corresponding elements.
- By default, `zip()` stops at the shortest iterable.
- `zip(..., strict=True)` raises `ValueError` when iterable lengths differ.
- `dict(zip(keys, values))` is a concise way to combine two lists into a dictionary.
- Choose clarity over unnecessarily compact code.

### Important Syntax at a Glance

| Tool | Syntax | Result |
|---|---|---|
| List comprehension | `[x * 2 for x in data]` | List |
| Set comprehension | `{x * 2 for x in data}` | Set |
| Dictionary comprehension | `{x: x * 2 for x in data}` | Dictionary |
| Generator expression | `(x * 2 for x in data)` | Generator |
| Basic unpacking | `a, b = iterable` | Values assigned to variables |
| Starred unpacking | `first, *rest = iterable` | Remaining values collected in a list |
| `enumerate()` | `enumerate(data, start=1)` | Index-value pairs |
| `zip()` | `zip(a, b)` | Paired tuples |
| Dictionary from two iterables | `dict(zip(keys, values))` | Dictionary |

---