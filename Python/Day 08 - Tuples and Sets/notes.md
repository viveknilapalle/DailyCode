# Day 08 — Tuples and Sets

## 2. What Is a Tuple?

A **tuple** is an ordered collection of elements. It is **immutable**, meaning its element references cannot be reassigned, added or removed after creation.

Characteristics:
- Ordered: elements retain their positions.
- Immutable: the tuple's structure cannot be changed.
- Allows duplicates.
- Allows mixed data types.
- Supports indexing, slicing and iteration.

```python
student = ("Amit", 21, 8.5, True)

print(student)
print(student[0])  # Amit
```

Tuples are useful for fixed groups of related values, such as coordinates, RGB colors and records.

## 3. Creating Tuples

### 3.1 Parentheses

```python
numbers = (10, 20, 30, 40)
names = ("Asha", "Ravi", "Neha")
mixed = (10, "Python", 3.5, True)
```

### 3.2 Empty Tuple

```python
empty = ()
another_empty = tuple()

print(type(empty))  # <class 'tuple'>
```

### 3.3 Single-Element Tuple

A single-element tuple requires a trailing comma. The comma creates the tuple; parentheses mainly group the expression.

```python
not_a_tuple = (10)
single = (10,)
also_single = 10,

print(type(not_a_tuple))  # int
print(type(single))       # tuple
```

### 3.4 The `tuple()` Constructor

`tuple()` converts an iterable into a tuple.

```python
letters = tuple("Python")
print(letters)  # ('P', 'y', 't', 'h', 'o', 'n')

numbers = tuple([10, 20, 30])
print(numbers)  # (10, 20, 30)

values = tuple(range(1, 5))
print(values)  # (1, 2, 3, 4)
```

### 3.5 Parentheses Are Optional in Some Cases

Comma-separated values are packed into a tuple:

```python
coordinates = 10, 20
print(coordinates)  # (10, 20)
```

Use parentheses for clarity in most tuple definitions.

---

## 4. Tuple Indexing, Slicing and Length

Tuples use zero-based indexing, just like lists.

```python
languages = ("Python", "Java", "C++", "JavaScript")

print(languages[0])   # Python
print(languages[2])   # C++
print(languages[-1])  # JavaScript
print(languages[-2])  # C++
print(len(languages)) # 4
```

### Slicing

Syntax: `tuple_name[start:stop:step]`

- `start`: starting index, included.
- `stop`: ending index, excluded.
- `step`: distance between selected indexes.

```python
numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])  # (20, 30, 40)
print(numbers[:3])   # (10, 20, 30)
print(numbers[2:])   # (30, 40, 50, 60)
print(numbers[::2])  # (10, 30, 50)
print(numbers[::-1]) # (60, 50, 40, 30, 20, 10)
```

Slicing creates a new tuple. Direct indexing outside the valid range raises `IndexError`; slicing safely adjusts out-of-range boundaries.

---

## 5. Tuple Immutability

You cannot reassign, add or remove tuple elements.

```python
numbers = (10, 20, 30)

# numbers[0] = 99  # TypeError
# numbers.append(40)  # AttributeError
# numbers.remove(20) # AttributeError
```

If you need a changed tuple, create a new one:

```python
numbers = (10, 20, 30)
updated = (99,) + numbers[1:]

print(updated)  # (99, 20, 30)
print(numbers)  # (10, 20, 30)
```

### Mutable Objects Inside a Tuple

A tuple cannot have its element references reassigned, but it can contain a mutable object such as a list. That inner object can still change.

```python
data = (10, 20, [30, 40])
data[2].append(50)

print(data)  # (10, 20, [30, 40, 50])
```

The tuple still refers to the same list; the list itself was modified.

---

## 6. Tuple Packing and Unpacking

### 6.1 Packing

Packing combines multiple values into one tuple.

```python
student = "Amit", 21, 8.5
print(student)  # ('Amit', 21, 8.5)
```

### 6.2 Unpacking

Unpacking assigns tuple elements to variables.

```python
student = ("Amit", 21, 8.5)
name, age, cgpa = student

print(name)  # Amit
print(age)   # 21
print(cgpa)  # 8.5
```

The number of targets must match the number of values unless starred unpacking is used.

```python
values = (10, 20, 30)
# a, b = values  # ValueError: too many values to unpack
a, b, c = values
```

### 6.3 Swapping Variables

```python
a = 10
b = 20

a, b = b, a

print(a)  # 20
print(b)  # 10
```

This uses packing and unpacking.

### 6.4 Extended Unpacking with `*`

The starred target collects remaining values into a list.

```python
numbers = (10, 20, 30, 40, 50)
first, *middle, last = numbers

print(first)   # 10
print(middle)  # [20, 30, 40]
print(last)    # 50
```

More examples:

```python
first, *remaining = (1, 2, 3, 4)
*beginning, last = (1, 2, 3, 4)
```

Only one starred target is allowed at a given unpacking level.

### 6.5 Unpacking in a Loop

```python
students = [
    ("Asha", 85),
    ("Ravi", 90),
    ("Neha", 92)
]

for name, marks in students:
    print(name, marks)
```

This is useful when each tuple represents a record with a fixed structure.

---

## 7. Tuple Methods

Tuples have two commonly used methods.

### 7.1 `count()`

Counts occurrences of a value.

Syntax: `tuple_name.count(value)`

- Argument: Value to count.
- Returns: An integer.
- Does not modify the tuple.

```python
numbers = (10, 20, 10, 30, 10)
print(numbers.count(10))  # 3
print(numbers.count(50))  # 0
```

### 7.2 `index()`

Returns the index of the first occurrence.

Syntax: `tuple_name.index(value, start, end)`

- `value`: Value to find.
- `start`: Optional starting position.
- `end`: Optional stopping boundary, excluded.
- Returns: Index of first match.
- Raises `ValueError` if the value is absent.

```python
languages = ("Python", "Java", "C++", "Python")

print(languages.index("Java"))       # 1
print(languages.index("Python"))     # 0
print(languages.index("Python", 1))  # 3
```

If a value may be absent, check membership before calling `index()`.

---

## 8. What Is a Set?

A **set** is an unordered collection of unique elements.

Characteristics:
- Stores unique elements; duplicates are removed.
- Does not provide positional indexing or slicing.
- A regular set is mutable.
- Membership checks are typically efficient.
- Elements must be hashable. Integers, strings and tuples containing only hashable elements can be members; lists and dictionaries cannot.

```python
numbers = {10, 20, 30, 20, 10}
print(numbers)  # {10, 20, 30}; display order may vary
```

Do not depend on the display order of a set.

## 9. Creating Sets

### 9.1 Curly Braces

```python
numbers = {10, 20, 30}
fruits = {"Apple", "Banana", "Mango"}
```

### 9.2 Empty Set

An empty pair of braces creates a dictionary, not a set.

```python
empty_dict = {}
empty_set = set()

print(type(empty_dict))  # dict
print(type(empty_set))   # set
```

### 9.3 `set()` Constructor

`set()` converts an iterable into a set and removes duplicates.

```python
numbers = set([10, 20, 20, 30, 10])
print(numbers)  # {10, 20, 30}; order may vary

letters = set("banana")
print(letters)  # Unique characters; order may vary
```

### 9.4 Set Elements Must Be Hashable

```python
valid = {10, 3.5, "Python", (1, 2)}

# invalid = {10, [20, 30]}  # TypeError: list is unhashable
# invalid = {{"name": "Asha"}}  # TypeError: dict is unhashable
```

A tuple can be a set element only if all its contained elements are hashable.

---

## 10. Adding and Removing Set Elements

### 10.1 `add()`

Adds one element.

Syntax: `set_name.add(element)`

- Argument: One hashable element.
- Returns: `None`.
- Modifies the original set.
- Adding an existing element has no effect.

```python
numbers = {10, 20, 30}
numbers.add(40)
numbers.add(20)
```

### 10.2 `update()`

Adds elements from one or more iterables.

Syntax: `set_name.update(iterable1, iterable2, ...)`

- Arguments: Iterables containing hashable elements.
- Returns: `None`.
- Modifies the original set.

```python
numbers = {10, 20}
numbers.update([20, 30, 40])
print(numbers)  # Contains 10, 20, 30 and 40
```

### 10.3 `remove()`

Removes a specified element.

```python
numbers = {10, 20, 30}
numbers.remove(20)
```

Returns `None`; raises `KeyError` if the element does not exist.

### 10.4 `discard()`

Removes an element if it exists.

```python
numbers = {10, 20, 30}
numbers.discard(50)  # No error if 50 is absent
```

Returns `None`; does not raise an error if the element is absent.

### 10.5 `pop()`

Removes and returns an arbitrary element.

```python
numbers = {10, 20, 30}
removed = numbers.pop()

print("Removed:", removed)
print("Remaining:", numbers)
```

- Takes no index because sets have no positions.
- Raises `KeyError` if the set is empty.
- Do not assume which element will be removed.

### 10.6 `clear()`

Removes all elements while keeping the set object.

```python
numbers = {10, 20, 30}
numbers.clear()
print(numbers)  # set()
```

### 10.7 Comparison

| Method | If element is absent | Return value |
|---|---|---|
| `remove(x)` | Raises `KeyError` | `None` |
| `discard(x)` | Does nothing | `None` |
| `pop()` | Raises `KeyError` if empty | Removed element |
| `clear()` | Empties the set | `None` |

---

## 11. Set Operations

Consider:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
```

### 11.1 Union

Union combines all unique elements from both sets.

Operator: `|`  
Method: `union()`

```python
print(A | B)
print(A.union(B))
# {1, 2, 3, 4, 5, 6} (order may vary)
```

### 11.2 Intersection

Intersection returns elements common to both sets.

Operator: `&`  
Method: `intersection()`

```python
print(A & B)
print(A.intersection(B))
# {3, 4}
```

### 11.3 Difference

Difference returns elements present in the first set but not the second.

Operator: `-`  
Method: `difference()`

```python
print(A - B)  # {1, 2}
print(B - A)  # {5, 6}
```

Difference is directional: `A - B` is not generally the same as `B - A`.

### 11.4 Symmetric Difference

Returns elements present in either set, but not both.

Operator: `^`  
Method: `symmetric_difference()`

```python
print(A ^ B)
print(A.symmetric_difference(B))
# {1, 2, 5, 6}
```

### 11.5 Comparison Table

| Operation | Result | Meaning |
|---|---|---|
| `A \| B` | `{1, 2, 3, 4, 5, 6}` | All unique elements |
| `A & B` | `{3, 4}` | Common elements |
| `A - B` | `{1, 2}` | Only in A |
| `B - A` | `{5, 6}` | Only in B |
| `A ^ B` | `{1, 2, 5, 6}` | In one set, not both |

These operations return new sets and do not modify A or B.

Methods such as `union()`, `intersection()`, `difference()` and `symmetric_difference()` can accept other iterables. Their operator equivalents generally require set operands.

```python
A = {1, 2, 3}
print(A.union([3, 4, 5]))
# {1, 2, 3, 4, 5}
```

---

## 12. Updating a Set with Set Operations

Updating methods modify the original set.

| Method | Operator | Effect |
|---|---|---|
| `update(other)` | `|=` | Add all elements from other |
| `intersection_update(other)` | `&=` | Keep only common elements |
| `difference_update(other)` | `-=` | Remove elements found in other |
| `symmetric_difference_update(other)` | `^=` | Keep elements in exactly one |

```python
A = {1, 2, 3}
A.update({3, 4})
print(A)  # {1, 2, 3, 4}

A = {1, 2, 3}
A.intersection_update({2, 3, 4})
print(A)  # {2, 3}

A = {1, 2, 3}
A.difference_update({2})
print(A)  # {1, 3}

A = {1, 2, 3}
A.symmetric_difference_update({3, 4})
print(A)  # {1, 2, 4}
```

These updating methods return `None`.

---

## 13. Set Relationships and Membership

### 13.1 Membership

```python
languages = {"Python", "Java", "C++"}
print("Python" in languages)          # True
print("JavaScript" not in languages)  # True
```

### 13.2 Subset

A set A is a subset of B if every element of A is also in B.

Operator: `<=`  
Method: `issubset()`

```python
A = {1, 2}
B = {1, 2, 3, 4}

print(A <= B)          # True
print(A.issubset(B))   # True
```

A proper subset uses `<`: A must be a subset of B and not equal to B.

### 13.3 Superset

A set A is a superset of B if it contains every element of B.

Operator: `>=`  
Method: `issuperset()`

```python
A = {1, 2, 3, 4}
B = {1, 2}

print(A >= B)           # True
print(A.issuperset(B))  # True
```

A proper superset uses `>`.

### 13.4 Disjoint Sets

Two sets are disjoint if they have no elements in common.

```python
A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))  # True
```

---

## 14. What Is a `frozenset`?

A **frozenset** is an immutable version of a set.

Characteristics:
- Contains unique, hashable elements.
- Does not support adding or removing elements.
- Supports non-mutating set operations and comparisons.
- Can be used as a dictionary key or as an element of another set because it is hashable.

### 14.1 Creating a Frozenset

```python
numbers = frozenset([10, 20, 20, 30])
print(numbers)  # frozenset({10, 20, 30})
empty = frozenset()
```

### 14.2 Immutable Behavior

```python
numbers = frozenset([10, 20, 30])

# numbers.add(40)     # AttributeError
# numbers.remove(20)  # AttributeError
```

### 14.3 Supported Operations

```python
A = frozenset([1, 2, 3])
B = frozenset([3, 4, 5])

print(A | B)  # Union
print(A & B)  # Intersection
print(A - B)  # Difference
print(A ^ B)  # Symmetric difference
```

### 14.4 Frozenset as a Dictionary Key

```python
permissions = {
    frozenset(["read", "write"]): "Editor",
    frozenset(["read"]): "Viewer"
}

print(permissions[frozenset(["read"])])
# Viewer
```

A regular set cannot be used as a dictionary key because it is mutable and unhashable.

---

## 15. Choosing Between Lists, Tuples and Sets

| Feature | List | Tuple | Set |
|---|---|---|---|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` | `{1, 2, 3}` |
| Ordered sequence | Yes | Yes | No positional order |
| Mutable | Yes | No | Yes |
| Duplicates | Allowed | Allowed | Not stored |
| Indexing | Yes | Yes | No |
| Slicing | Yes | Yes | No |
| Typical use | Changeable sequence | Fixed sequence/record | Unique values and set operations |

### Use a List When
- You need an ordered, changeable sequence.
- Values may be added, removed or updated.
- Duplicate values are meaningful.
- Indexing and slicing are required.

Examples: shopping cart, expense history, student marks.

### Use a Tuple When
- The collection represents a fixed group of values.
- You want to prevent accidental reassignment of its elements.
- Position has a defined meaning.
- You need a hashable collection (all contained values must be hashable).

Examples: coordinates `(x, y)`, RGB values `(255, 0, 0)`, database records.

### Use a Set When
- You need unique values.
- You want to remove duplicates.
- You need common or different elements.
- Membership checks matter more than positional order.

Examples: unique visitor IDs, tags, course enrollments.

### Use a Frozenset When
- You need a unique collection that cannot be modified.
- You need a set-like object as a dictionary key or another set's element.

Quick guide:
- Ordered, changeable sequence → **list**
- Ordered, fixed sequence → **tuple**
- Unique, changeable collection → **set**
- Unique, immutable collection → **frozenset**

---

## 16. Practical Application — Remove Duplicates and Find Common Elements

### 16.1 Problem Statement

Given two lists, write a program to:
1. Remove duplicate values from each list.
2. Find elements common to both lists.
3. Find elements only in the first list.
4. Find elements only in the second list.
5. Find all unique elements across both lists.

```python
list_a = [1, 2, 2, 3, 4, 5]
list_b = [3, 4, 4, 5, 6, 7]
```

### 16.2 Understand the Approach

Convert each list into a set. Duplicate values disappear:

```python
set_a = set(list_a)
set_b = set(list_b)
```

Then use:
- Common elements: `set_a & set_b`
- Only in first list: `set_a - set_b`
- Only in second list: `set_b - set_a`
- All unique elements: `set_a | set_b`

### 16.3 Example Implementation

Try writing this yourself before comparing your solution.

```python
list_a = [1, 2, 2, 3, 4, 5]
list_b = [3, 4, 4, 5, 6, 7]

set_a = set(list_a)
set_b = set(list_b)

common = set_a & set_b
only_a = set_a - set_b
only_b = set_b - set_a
all_unique = set_a | set_b

print("Original List A:", list_a)
print("Original List B:", list_b)
print("List A without duplicates:", set_a)
print("List B without duplicates:", set_b)
print("Common elements:", common)
print("Only in List A:", only_a)
print("Only in List B:", only_b)
print("All unique elements:", all_unique)
```

Set display order may vary.

### 16.4 Expected Results

- Unique values in A: `{1, 2, 3, 4, 5}`
- Unique values in B: `{3, 4, 5, 6, 7}`
- Common values: `{3, 4, 5}`
- Only in A: `{1, 2}`
- Only in B: `{6, 7}`
- All unique values: `{1, 2, 3, 4, 5, 6, 7}`

### 16.5 Preserve Original Order While Removing Duplicates

Converting a list to a set is convenient, but sets do not guarantee the original sequence order. If order matters, use `dict.fromkeys()`:

```python
numbers = [3, 1, 2, 1, 3, 4]
unique_numbers = list(dict.fromkeys(numbers))

print(unique_numbers)
# [3, 1, 2, 4]
```

This keeps the first occurrence of each value in insertion order.

### 16.6 Find Common Elements While Preserving First-List Order

```python
list_a = [5, 2, 3, 2, 1, 4]
list_b = [2, 4, 6]

set_b = set(list_b)
common = []

for value in list_a:
    if value in set_b and value not in common:
        common.append(value)

print(common)  # [2, 4]
```

This preserves the order in which common values first appear in `list_a`.

---

## 17. Common Mistakes and Best Practices

### Mistake 1: Forgetting the Comma in a Single-Element Tuple

```python
value = (10)
print(type(value))  # int
```

Correct:

```python
value = (10,)
print(type(value))  # tuple
```

### Mistake 2: Trying to Modify a Tuple

```python
numbers = (10, 20, 30)
# numbers[0] = 99  # TypeError
```

Create a new tuple if a changed tuple is required.

### Mistake 3: Using `{}` for an Empty Set

```python
empty = {}
print(type(empty))  # dict
```

Use `set()` for an empty set.

### Mistake 4: Expecting Set Indexing

```python
numbers = {10, 20, 30}
# print(numbers[0])  # TypeError
```

Use a list if positional access is required.

### Mistake 5: Adding an Unhashable Element

```python
numbers = {1, 2, 3}
# numbers.add([4, 5])  # TypeError
numbers.add((4, 5))
```

Set elements must be hashable. A tuple is hashable only when all its elements are hashable.

### Mistake 6: Confusing `remove()` and `discard()`

- `remove(x)` raises `KeyError` if `x` is absent.
- `discard(x)` does nothing if `x` is absent.

### Mistake 7: Assuming a Set Has a Stable Display Order

Do not depend on the apparent order of set elements. If predictable order is needed:

```python
numbers = {40, 10, 30, 20}
print(sorted(numbers))  # [10, 20, 30, 40]
```

### Best Practices
- Use tuples for fixed records and lists for changeable sequences.
- Use sets when uniqueness or set operations are important.
- Use `frozenset` when a set must be immutable or used as a dictionary key.
- Remember the comma in a one-element tuple.
- Use `set()` to create an empty set.
- Check that values are hashable before adding them to a set.
- Convert a set to a sorted list when predictable order is required.
- Use `dict.fromkeys()` to remove duplicates while preserving first-occurrence order.

---

## 18. Independent Practice Questions

Create your solutions in `practice.py`. Attempt the questions yourself before looking for solutions.

### Level 1 — Tuple Basics

1. Create a tuple containing five integers and print it.
2. Create a tuple containing a string, integer, float and boolean.
3. Create an empty tuple using two different approaches.
4. Create a single-element tuple and verify its type.
5. Convert a list into a tuple.
6. Access the first, third and last elements of a tuple.
7. Print a tuple using negative indexing.
8. Extract the first three elements using slicing.
9. Reverse a tuple using slicing.
10. Find the length of a tuple using `len()`.

### Level 2 — Packing, Unpacking and Methods

11. Pack three values into a tuple and print the result.
12. Unpack a tuple into separate variables.
13. Swap two variables using tuple unpacking.
14. Use starred unpacking to collect middle elements into a list.
15. Use `count()` to count occurrences of a value.
16. Use `index()` to find the first occurrence of a value.
17. Check whether a value exists before calling `index()`.
18. Iterate through a tuple using a `for` loop.
19. Create a list of student records as tuples and unpack each record in a loop.
20. Create a new tuple by combining two existing tuples.

### Level 3 — Set Basics

21. Create a set containing duplicate values and observe the result.
22. Create an empty set and verify its type.
23. Convert a list with duplicates into a set.
24. Add one element using `add()`.
25. Add multiple elements using `update()`.
26. Remove an element using `remove()`.
27. Use `discard()` with a value that does not exist.
28. Use `pop()` and display the removed element.
29. Check whether an element exists using `in`.
30. Find the number of unique elements in a list using a set and `len()`.

### Level 4 — Set Operations

31. Find the union of two sets using `|`.
32. Find the intersection using `&`.
33. Find the difference in both directions.
34. Find the symmetric difference using `^`.
35. Repeat the four operations using their methods.
36. Check whether one set is a subset of another.
37. Check whether one set is a superset of another.
38. Check whether two sets are disjoint.
39. Update a set using `intersection_update()`.
40. Use `difference_update()` to remove common values from a set.

### Level 5 — Mini Challenges

41. **Remove Duplicates:** Accept a list and display unique values.
42. **Common Elements:** Accept two lists and display common unique elements.
43. **Unique Visitors:** Given two lists of visitor IDs, find the total number of unique visitors.
44. **Course Enrollment:** Given two sets of student IDs, find students enrolled in both courses.
45. **Exclusive Enrollment:** Find students enrolled in only one of two courses.
46. **Vowel Collector:** Given a word, find the unique vowels present in it.
47. **Duplicate Counter:** Count duplicate occurrences; define whether this means repeats beyond the first occurrence or distinct values that repeat.
48. **Tuple Records:** Store student records as tuples and display details using unpacking.
49. **Permission Groups:** Use frozensets to represent fixed permission groups and use them as dictionary keys.
50. **List vs Set Comparison:** Remove duplicates while preserving order, then compare the result with `list(set(values))`.

---

## 19. Interview and Revision Questions

1. What is a tuple in Python?
2. What is the difference between a list and a tuple?
3. Why are tuples called immutable?
4. Can a tuple contain duplicate elements?
5. Can a tuple contain a list?
6. How do you create an empty tuple?
7. Why is a comma necessary for a single-element tuple?
8. What are tuple packing and unpacking?
9. How does extended unpacking with `*` work?
10. What do `count()` and `index()` do?
11. What is a set in Python?
12. Why does a set remove duplicate elements?
13. Does a set support indexing or slicing?
14. Why must set elements be hashable?
15. How do you create an empty set?
16. What is the difference between `add()` and `update()`?
17. What is the difference between `remove()` and `discard()`?
18. What does `pop()` return when used on a set?
19. Explain union and intersection.
20. Explain difference and symmetric difference.
21. What is the difference between `A - B` and `B - A`?
22. What is the difference between set operation methods and updating methods?
23. What are subset and superset relationships?
24. What does `isdisjoint()` check?
25. What is a frozenset?
26. How is a frozenset different from a regular set?
27. Why can a frozenset be used as a dictionary key?
28. When should you choose a list over a set?
29. How can you remove duplicates while preserving list order?
30. How would you find common elements between two lists?

---

## 20. Quick Revision Summary

| Concept | Key point |
|---|---|
| Tuple | Ordered, immutable collection |
| Tuple creation | `values = (10, 20, 30)` |
| Empty tuple | `()` or `tuple()` |
| Single-element tuple | `(10,)` |
| Tuple constructor | `tuple(iterable)` |
| Packing | Combine values into a tuple |
| Unpacking | Assign tuple elements to variables |
| Extended unpacking | `first, *middle, last = values` |
| Tuple count | `values.count(item)` |
| Tuple index | `values.index(item)` |
| Set | Mutable collection of unique elements |
| Empty set | `set()` |
| Set constructor | `set(iterable)` |
| Add one element | `add(value)` |
| Add multiple elements | `update(iterable)` |
| Remove with error if absent | `remove(value)` |
| Remove safely if absent | `discard(value)` |
| Remove arbitrary element | `pop()` |
| Union | `A \| B` |
| Intersection | `A & B` |
| Difference | `A - B` |
| Symmetric difference | `A ^ B` |
| Subset | `A <= B` |
| Superset | `A >= B` |
| Disjoint | `A.isdisjoint(B)` |
| Immutable set | `frozenset(iterable)` |
| Preserve order while deduplicating | `list(dict.fromkeys(values))` |

### Important Method Return Values

| Type | Method | Modifies original? | Return value |
|---|---|---:|---|
| Tuple | `count()` | No | Integer count |
| Tuple | `index()` | No | First matching index |
| Set | `add()` | Yes | `None` |
| Set | `update()` | Yes | `None` |
| Set | `remove()` | Yes | `None` |
| Set | `discard()` | Yes | `None` |
| Set | `pop()` | Yes | Removed element |
| Set | `clear()` | Yes | `None` |
| Set | `union()` | No | New set |
| Set | `intersection()` | No | New set |
| Set | `difference()` | No | New set |
| Set | `symmetric_difference()` | No | New set |

