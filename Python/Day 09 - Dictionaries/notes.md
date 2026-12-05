# Day 09 — Dictionaries

## 2. What Is a Dictionary?

A **dictionary** is a built-in Python data structure that stores information as **key-value pairs**. Each key identifies a value, so data is retrieved using a meaningful key rather than a numeric position.

```python
student = {
    "name": "Aarav",
    "age": 20,
    "course": "Computer Science"
}
```

- `"name"`, `"age"`, and `"course"` are keys.
- `"Aarav"`, `20`, and `"Computer Science"` are their values.

### 2.1 Important Characteristics

1. **Key-value structure:** Information is stored in pairs.
2. **Unique keys:** A dictionary cannot contain two separate entries with the same key. Assigning to an existing key replaces its value.
3. **Hashable keys:** Keys must be hashable. Common examples include strings, integers, floats, booleans, and suitable tuples.
4. **Flexible values:** Values can be any Python object, including lists and other dictionaries.
5. **Mutable:** Entries can be added, changed, or removed.
6. **Insertion order:** Modern Python dictionaries preserve the order in which keys are inserted.
7. **Key-based lookup:** Dictionaries are designed for efficient lookup by key.

Use a dictionary when information has meaningful labels, such as student IDs and marks, product names and prices, or usernames and email addresses.

---

## 3. Creating Dictionaries

### 3.1 Using Curly Braces

```python
student = {
    "name": "Aarav",
    "age": 20,
    "marks": 87.5
}
print(student)
```

### 3.2 Creating an Empty Dictionary

```python
student = {}
another_student = dict()

print(type(student))  # <class 'dict'>
```

**Important:** `{}` creates an empty dictionary, not an empty set. Use `set()` for an empty set.

### 3.3 Using the `dict()` Constructor

```python
student = dict(name="Aarav", age=20, marks=87.5)
```

Keyword-style arguments are convenient when keys are valid Python identifiers. For other key names, use a dictionary literal or an iterable of pairs:

```python
product = dict([
    ("product name", "Keyboard"),
    ("price", 1200),
    ("in_stock", True)
])
```

### 3.4 Creating a Dictionary from Two Sequences

`zip()` pairs corresponding keys and values.

```python
subjects = ["Python", "SQL", "Statistics"]
marks = [90, 85, 88]

result = dict(zip(subjects, marks))
print(result)
# {'Python': 90, 'SQL': 85, 'Statistics': 88}
```

Ordinary `zip()` stops when the shortest input iterable is exhausted.

### 3.5 Duplicate Keys

If the same key appears more than once in a dictionary literal, the last value is retained.

```python
scores = {
    "Python": 80,
    "SQL": 75,
    "Python": 95
}
print(scores)  # {'Python': 95, 'SQL': 75}
```

If a key needs to represent multiple values, store a collection such as a list as its value.

---

## 4. Dictionary Keys and Values

### 4.1 Keys Must Be Hashable

Dictionary keys must be hashable. In ordinary use, this means choosing immutable objects with stable equality and hash behavior.

Valid examples:

```python
data = {
    "name": "Aarav",
    101: "Student ID",
    3.14: "Pi",
    (10, 20): "Coordinates"
}
```

Invalid examples:

```python
# Lists are mutable and unhashable:
# data = {[1, 2]: "value"}

# Dictionaries are mutable and unhashable:
# data = {{"a": 1}: "value"}

# Sets are mutable and unhashable:
# data = {{1, 2}: "value"}
```

A `frozenset` can be used as a key if all its elements are hashable.

### 4.2 Values Can Be Any Python Object

```python
student = {
    "name": "Aarav",
    "marks": [85, 90, 88],
    "address": {"city": "Pune", "state": "Maharashtra"},
    "active": True,
    "subjects": ("Python", "SQL")
}
```

### 4.3 Keys Must Be Unique, Values Do Not

```python
students = {
    101: "Riya",
    102: "Aarav",
    103: "Riya"
}
```

Different keys can map to the same value.

---

## 5. Accessing Dictionary Values

### 5.1 Using Square Brackets

Use `dictionary[key]` when you expect the key to exist.

```python
student = {"name": "Aarav", "age": 20, "marks": 87}

print(student["name"])   # Aarav
print(student["marks"])  # 87
```

If the key is absent, Python raises a `KeyError`.

```python
# print(student["email"])  # KeyError
```

### 5.2 Using `get()`

`get()` retrieves a value without raising `KeyError` when the key is missing.

**Syntax:**

```python
dictionary.get(key, default=None)
```

**Arguments:**
- `key`: The key to look up.
- `default`: Optional fallback returned when the key is absent. Defaults to `None`.

**Return value:** The stored value if the key exists; otherwise the supplied default or `None`.

```python
student = {"name": "Aarav", "age": 20}

print(student.get("name"))              # Aarav
print(student.get("marks"))             # None
print(student.get("marks", 0))          # 0
print(student.get("email", "Not set"))  # Not set
```

### 5.3 Square Brackets Versus `get()`

| Situation | Recommended approach |
|---|---|
| The key is required and should exist | `dictionary[key]` |
| The key may be missing | `dictionary.get(key)` |
| A fallback value is useful | `dictionary.get(key, default)` |
| A missing key should be treated as an error | `dictionary[key]` |

**Important:** `get()` does not insert the default into the dictionary. It only returns it.

---

## 6. Inserting and Updating Entries

### 6.1 Insert a New Entry

Assigning to a key that does not exist adds it.

```python
student = {"name": "Aarav", "age": 20}
student["course"] = "Computer Science"
print(student)
```

### 6.2 Update an Existing Value

Assigning to an existing key replaces its value.

```python
student = {"name": "Aarav", "marks": 75}
student["marks"] = 92
print(student)  # {'name': 'Aarav', 'marks': 92}
```

### 6.3 The `update()` Method

`update()` inserts new key-value pairs and replaces values for keys that already exist.

**Syntax:**

```python
dictionary.update([other], **kwargs)
```

**Arguments:**
- `other`: Optional mapping or iterable of key-value pairs.
- Keyword arguments: Optional additional key-value pairs.

**Return value:** `None`. The original dictionary is modified in place.

```python
student = {"name": "Aarav", "age": 20, "marks": 80}

student.update({
    "age": 21,
    "marks": 95,
    "course": "Computer Science"
})
print(student)
```

Using keyword arguments:

```python
student.update(city="Pune", active=True)
```

Using an iterable of pairs:

```python
student.update([
    ("age", 22),
    ("department", "CSE")
])
```

### 6.4 Assignment Versus `update()`

```python
student["marks"] = 95
# Add or update one entry.

student.update({"age": 21, "city": "Pune"})
# Add or update several entries.
```

---

## 7. Removing Dictionary Entries

### 7.1 `del`

Deletes an entry using its key.

```python
student = {"name": "Aarav", "age": 20, "marks": 85}
del student["age"]
print(student)
```

If the key does not exist, `del` raises `KeyError`.

You can also delete the variable itself:

```python
del student
```

Using `student` afterward raises `NameError` unless it is assigned again.

### 7.2 `pop()`

Removes the specified key and returns its value.

**Syntax:**

```python
dictionary.pop(key, default)
```

**Arguments:**
- `key`: Required key to remove.
- `default`: Optional fallback returned if the key is missing.

**Return value:** The removed value, or the supplied default if the key is absent.

```python
student = {"name": "Aarav", "age": 20, "marks": 85}

removed_marks = student.pop("marks")
print(removed_marks)  # 85
print(student)
```

If the key is absent and no default is supplied, `pop()` raises `KeyError`.

```python
email = student.pop("email", "No email found")
```

### 7.3 `popitem()`

Removes and returns the last inserted key-value pair as a tuple.

**Syntax:** `dictionary.popitem()`

**Arguments:** None.

**Return value:** A `(key, value)` tuple.

```python
student = {"name": "Aarav", "age": 20, "marks": 85}
last_item = student.popitem()
print(last_item)  # ('marks', 85)
```

It raises `KeyError` if the dictionary is empty.

### 7.4 `clear()`

Removes all entries while leaving the dictionary object available.

```python
student = {"name": "Aarav", "age": 20}
student.clear()
print(student)  # {}
```

### 7.5 Comparison

| Operation | Effect | Return value |
|---|---|---|
| `del dictionary[key]` | Deletes a specified key | No value |
| `dictionary.pop(key)` | Deletes a specified key | Removed value |
| `dictionary.popitem()` | Deletes the last inserted pair | `(key, value)` tuple |
| `dictionary.clear()` | Removes all entries | `None` |

---

## 8. Important Dictionary Methods

`keys()`, `values()`, and `items()` return **view objects**. These views are dynamic: they reflect changes made to the dictionary.

### 8.1 `keys()`

Returns a view containing all keys.

**Syntax:** `dictionary.keys()`

**Arguments:** None.

**Return value:** A `dict_keys` view.

```python
student = {"name": "Aarav", "age": 20, "marks": 85}

print(student.keys())
# dict_keys(['name', 'age', 'marks'])

for key in student.keys():
    print(key)
```

You can also iterate directly over the dictionary to get its keys:

```python
for key in student:
    print(key)
```

### 8.2 `values()`

Returns a view containing all values.

**Syntax:** `dictionary.values()`

**Arguments:** None.

**Return value:** A `dict_values` view.

```python
student = {"name": "Aarav", "age": 20, "marks": 85}

print(student.values())

for value in student.values():
    print(value)
```

### 8.3 `items()`

Returns a view containing key-value pairs as tuples.

**Syntax:** `dictionary.items()`

**Arguments:** None.

**Return value:** A `dict_items` view containing `(key, value)` pairs.

```python
student = {"name": "Aarav", "age": 20, "marks": 85}

print(student.items())

for key, value in student.items():
    print(key, ":", value)
```

### 8.4 Comparison

| Method | What it provides | Example item |
|---|---|---|
| `keys()` | All keys | `"name"` |
| `values()` | All values | `"Aarav"` |
| `items()` | Key-value pairs | `("name", "Aarav")` |

### 8.5 `setdefault()`

`setdefault()` retrieves a key's value. If the key is missing, it inserts the key with the supplied default and returns that value.

**Syntax:**

```python
dictionary.setdefault(key, default=None)
```

**Arguments:**
- `key`: Key to look up.
- `default`: Optional value to insert if the key is absent. Defaults to `None`.

**Return value:** Existing value if present; otherwise the newly inserted default value.

```python
student = {"name": "Aarav", "age": 20}

age = student.setdefault("age", 18)
print(age)      # 20
print(student)  # age is unchanged

course = student.setdefault("course", "Computer Science")
print(course)
print(student)  # course has been added
```

A useful grouping pattern:

```python
groups = {}

groups.setdefault("CSE", []).append("Aarav")
groups.setdefault("CSE", []).append("Riya")
groups.setdefault("IT", []).append("Kabir")

print(groups)
# {'CSE': ['Aarav', 'Riya'], 'IT': ['Kabir']}
```

**Important:** `setdefault()` inserts only when the key is missing. It does not replace an existing value.

### 8.6 `copy()`

Creates a **shallow copy**.

**Syntax:** `dictionary.copy()`

**Arguments:** None.

**Return value:** A new dictionary containing the same key-value references.

```python
original = {"name": "Aarav", "marks": 90}
copied = original.copy()

copied["marks"] = 95

print(original)  # marks remains 90
print(copied)    # marks is 95
```

A shallow copy does not recursively copy nested mutable objects. Both dictionaries may still refer to the same nested list or dictionary.

### 8.7 `fromkeys()`

Creates a new dictionary using supplied keys and one initial value.

**Syntax:** `dict.fromkeys(iterable, value=None)`

**Arguments:**
- `iterable`: Keys to include.
- `value`: Optional value assigned to every key; defaults to `None`.

**Return value:** A new dictionary.

```python
subjects = ["Python", "SQL", "Statistics"]
marks = dict.fromkeys(subjects, 0)
print(marks)
# {'Python': 0, 'SQL': 0, 'Statistics': 0}
```

Be careful with a mutable default such as a list: every key refers to the same list.

```python
data = dict.fromkeys(["A", "B"], [])
data["A"].append(10)

print(data)  # Both values show [10], because the list is shared.
```

Use a dictionary comprehension to create separate lists:

```python
data = {key: [] for key in ["A", "B"]}
```

---

## 9. Iterating Through Dictionaries

### 9.1 Iterating Over Keys

```python
student = {"name": "Aarav", "age": 20, "marks": 85}

for key in student:
    print(key)
```

This is equivalent to iterating over `student.keys()`.

### 9.2 Iterating Over Values

```python
for value in student.values():
    print(value)
```

### 9.3 Iterating Over Key-Value Pairs

```python
for key, value in student.items():
    print(f"{key}: {value}")
```

This is usually the clearest way to access both keys and values.

### 9.4 Calculating a Total

```python
marks = {"Python": 90, "SQL": 85, "Statistics": 88}

total = 0
for mark in marks.values():
    total += mark

print("Total:", total)
```

Or use `sum()`:

```python
total = sum(marks.values())
```

### 9.5 Checking Whether a Key Exists

The `in` operator checks dictionary keys by default.

```python
student = {"name": "Aarav", "age": 20}

print("name" in student)                 # True
print("Aarav" in student)                # False
print("Aarav" in student.values())       # True
```

Use `not in` to check that a key is absent.

### 9.6 Avoid Changing Dictionary Size During Direct Iteration

Adding or removing keys while iterating over the same dictionary can raise a `RuntimeError`.

A safer deletion pattern is to iterate over a separate list of keys:

```python
scores = {"A": 10, "B": 20, "C": 30}

for key in list(scores.keys()):
    if scores[key] < 20:
        del scores[key]

print(scores)
```

---

## 10. Nested Dictionaries

A **nested dictionary** is a dictionary whose value contains another dictionary. It is useful for structured records.

### 10.1 Creating a Nested Dictionary

```python
students = {
    101: {
        "name": "Aarav",
        "age": 20,
        "marks": 90
    },
    102: {
        "name": "Riya",
        "age": 19,
        "marks": 95
    }
}
```

The outer dictionary uses student IDs as keys. Each value is an inner dictionary containing that student's details.

### 10.2 Accessing Nested Values

```python
print(students[101])
print(students[101]["name"])
print(students[102]["marks"])
```

### 10.3 Safely Accessing Nested Values

```python
student_name = students.get(101, {}).get("name", "Unknown")
print(student_name)
```

The empty dictionary is used if student ID `101` is absent.

### 10.4 Adding a New Record

```python
students[103] = {
    "name": "Kabir",
    "age": 21,
    "marks": 88
}
```

### 10.5 Updating a Nested Value

```python
students[101]["marks"] = 96
students[101]["city"] = "Pune"  # Add a new field
```

### 10.6 Removing a Nested Field or Record

```python
del students[101]["age"]  # Remove one field
students.pop(102)         # Remove an entire student record
```

### 10.7 Iterating Through Nested Dictionaries

```python
for student_id, details in students.items():
    print("Student ID:", student_id)

    for field, value in details.items():
        print(f"  {field}: {value}")
```

### 10.8 Nested Dictionary with Subject Marks

```python
students = {
    "Aarav": {"Python": 90, "SQL": 85, "Statistics": 88},
    "Riya": {"Python": 95, "SQL": 92, "Statistics": 91}
}

for name, subject_marks in students.items():
    total = sum(subject_marks.values())
    average = total / len(subject_marks)

    print(name)
    print("Total:", total)
    print("Average:", average)
```

Check that the marks dictionary is not empty before dividing by its length.

---

## 11. Practical Program 1 — Student Marks Register

### 11.1 Problem Statement

Build a program that stores student records and marks. It should allow the user to:

1. Add a student.
2. Enter marks for multiple subjects.
3. Display all student records.
4. Search for a student using their ID.
5. Update a student's marks.
6. Calculate total and average marks.
7. Display the highest-scoring student based on average marks.

### 11.2 Suggested Data Structure

Use a nested dictionary:

```python
students = {
    101: {
        "name": "Aarav",
        "marks": {
            "Python": 90,
            "SQL": 85,
            "Statistics": 88
        }
    }
}
```

The outer key is the student ID. The `"marks"` value is another dictionary containing subject names and marks.

### 11.3 Logic to Implement

**Add a student**
- Ask for a unique student ID.
- Check whether that ID already exists.
- Ask for the student's name.
- Collect subject marks.
- Store the record in the outer dictionary.

**Display all students**
- Iterate through `students.items()`.
- Print each student ID, name, and subject marks.

**Search for a student**
- Ask for a student ID.
- Use `get()` or membership testing to check whether it exists.
- Display the record if found; otherwise show a helpful message.

**Update marks**
- Find the student record.
- Ask for the subject and new marks.
- Update the subject entry in the nested marks dictionary.
- Decide how your program should handle a subject that does not already exist.

**Calculate total and average**
- Get the marks dictionary for the selected student.
- Calculate total using `sum()`.
- Calculate average using `total / len(marks)`.
- Handle the case where no subject marks have been entered.

**Find the highest average**
- Iterate through all student records.
- Calculate each student's average.
- Keep track of the student with the highest average.
- Handle an empty register and students without marks.

### 11.4 Validation Requirements

Consider these cases:
- Student IDs should be unique.
- Marks should be numeric.
- Marks should be within the allowed range, such as 0 to 100.
- A student may have no marks yet.
- Searching for an unknown student should not crash the program.
- Avoid dividing by zero when no subjects are recorded.

Start with a simple menu-driven program. You can separate operations into functions as an improvement.

---

## 12. Practical Program 2 — Word-Frequency Counter

### 12.1 Problem Statement

Build a program that accepts a sentence or paragraph and counts how many times each word appears.

Example input:

```text
python is easy and python is powerful
```

Expected frequency information:

```python
{
    "python": 2,
    "is": 2,
    "easy": 1,
    "and": 1,
    "powerful": 1
}
```

### 12.2 Basic Logic

1. Accept text from the user.
2. Convert it to lowercase so `Python` and `python` are treated equally.
3. Split the text into words.
4. Create an empty dictionary for frequencies.
5. Iterate over the words.
6. If a word already exists, increase its count.
7. Otherwise, insert it with a count of 1.
8. Display the resulting dictionary.

### 12.3 Counting with `get()`

The key statement is:

```python
frequency[word] = frequency.get(word, 0) + 1
```

Explanation:
- `frequency.get(word, 0)` retrieves the existing count.
- If the word is absent, it returns `0`.
- Adding `1` increments the count.
- Assignment stores the updated count.

### 12.4 Counting with `setdefault()`

Another approach:

```python
frequency.setdefault(word, 0)
frequency[word] += 1
```

The first statement initializes a missing word with zero. The second increments its count.

### 12.5 Improvements to Try

- Remove punctuation before splitting words.
- Display words in alphabetical order.
- Display the most frequent word.
- Display the total number of words.
- Display the number of unique words using `len(frequency)`.
- Allow multiple lines of text.

**Note:** `split()` separates text using whitespace by default. It does not automatically remove punctuation. For example, `"python"` and `"python,"` are different strings unless you normalize punctuation.

---

## 13. Common Dictionary Mistakes

### Mistake 1: Accessing a Missing Key

```python
student = {"name": "Aarav"}
# student["marks"]  # Raises KeyError
```

Use `get()` if the key may be absent.

### Mistake 2: Confusing `get()` with `setdefault()`

```python
data = {}

data.get("count", 0)
print(data)  # Still {}

data.setdefault("count", 0)
print(data)  # {'count': 0}
```

`get()` only retrieves. `setdefault()` also inserts when the key is absent.

### Mistake 3: Expecting `update()` to Return a New Dictionary

```python
data = {"a": 1}
result = data.update({"b": 2})

print(data)    # {'a': 1, 'b': 2}
print(result)  # None
```

`update()` modifies the original dictionary in place and returns `None`.

### Mistake 4: Using a Mutable Key

Lists, sets, and dictionaries cannot be dictionary keys because they are unhashable. Use suitable immutable keys such as strings, integers, or tuples.

### Mistake 5: Thinking `in` Checks Values

```python
data = {"name": "Aarav"}

print("Aarav" in data)          # False
print("Aarav" in data.values()) # True
```

`in` checks keys when used directly with a dictionary.

### Mistake 6: Changing Dictionary Size During Iteration

Do not add or remove keys from the dictionary being directly iterated over. Iterate over a copied list of keys when deletion is needed.

### Mistake 7: Forgetting That `pop()` Removes an Entry

`pop()` is not just a lookup operation. It removes the key and returns its value. Use `get()` when you only want to retrieve a value.

### Mistake 8: Sharing a Mutable Value with `fromkeys()`

```python
data = dict.fromkeys(["A", "B"], [])
```

Both keys refer to the same list. Use a dictionary comprehension to create separate lists.

### Mistake 9: Assuming a Shallow Copy Copies Nested Objects

`copy()` creates a new outer dictionary, but nested mutable objects are still shared.

### Mistake 10: Dividing by Zero

Before calculating `total / len(marks)`, check that `marks` is not empty.

---

## 14. Best Practices

- Choose meaningful and consistent key names.
- Use square brackets for required keys and `get()` for optional keys.
- Use `items()` when both keys and values are needed in a loop.
- Use `update()` when merging several entries.
- Use `setdefault()` when a missing key should be initialized.
- Use nested dictionaries for records with related fields.
- Validate user input before storing it.
- Avoid changing dictionary size during direct iteration.
- Remember that `update()` modifies the dictionary and returns `None`.
- Keep dictionary structures as simple as possible.
- Use `dict.fromkeys()` carefully when the default value is mutable.

---

## 15. Independent Practice Questions for `practice.py`

Create a `practice.py` file in your `Day-09` folder. Attempt these questions independently. Focus on writing the logic yourself rather than copying examples.

### Level 1 — Dictionary Fundamentals

1. Create a dictionary containing your name, age, city, and course. Print each value.
2. Create an empty dictionary and add five key-value pairs one by one.
3. Create a dictionary using the `dict()` constructor.
4. Create a dictionary from two lists: one containing subject names and the other containing marks.
5. Create a dictionary with integer keys and string values.
6. Demonstrate what happens when the same key is written twice in a dictionary literal.
7. Check whether a particular key exists in a dictionary.
8. Check whether a particular value exists in a dictionary.
9. Print the number of entries in a dictionary.
10. Create a dictionary where one value is a list and another is a nested dictionary.

### Level 2 — Access, Insert, Update and Delete

11. Retrieve a value using square brackets.
12. Retrieve a possibly missing key using `get()`.
13. Use `get()` to return `"Not Available"` when a key is missing.
14. Add a new key-value pair to an existing dictionary.
15. Update the value of an existing key.
16. Update three dictionary entries using `update()`.
17. Merge two dictionaries using `update()`.
18. Remove a key using `del`.
19. Remove a key using `pop()` and display the returned value.
20. Use `pop()` with a default for a key that may not exist.
21. Remove the last inserted pair using `popitem()`.
22. Empty a dictionary using `clear()`.

### Level 3 — Dictionary Methods and Iteration

23. Print all keys using `keys()`.
24. Print all values using `values()`.
25. Print all key-value pairs using `items()`.
26. Iterate through a dictionary and print each key and value.
27. Calculate the sum of all numeric values in a dictionary.
28. Calculate the average of all numeric values in a dictionary.
29. Use `setdefault()` to initialize a missing key.
30. Use `setdefault()` to group several names by department.
31. Create a shallow copy of a dictionary and modify the copy.
32. Create a dictionary of five subjects, each initialized with zero marks, using `fromkeys()`.
33. Create a dictionary with separate empty lists for three keys using a dictionary comprehension.
34. Create a dictionary from a list of words where each word maps to its length.

### Level 4 — Nested Dictionaries

35. Create a nested dictionary containing details of three students.
36. Print the name of the student whose ID is 102.
37. Update the marks of one student in a nested dictionary.
38. Add a new subject and its marks to a student's record.
39. Iterate through all students and print their details.
40. Calculate the total marks of every student.
41. Find the student with the highest total marks.
42. Safely access a nested value when the outer key may not exist.
43. Delete one field from an inner dictionary.
44. Delete an entire student record from the outer dictionary.

### Level 5 — Practical Problems

45. **Student Marks Register:** Build a menu-driven program to add, search, display, and update student records.
46. **Student Result Calculator:** Store subject marks in a dictionary and calculate total, average, and grade for each student.
47. **Word-Frequency Counter:** Count the occurrences of every word in a sentence.
48. **Most Frequent Word:** Find the word with the highest frequency in a paragraph.
49. **Character Frequency:** Count how many times each character appears in a string.
50. **Inventory Manager:** Store product names and quantities. Allow the user to add stock, update quantities, and remove products.
51. **Phone Book:** Store names and phone numbers. Support adding, searching, updating, and deleting contacts.
52. **Department Grouping:** Given a list of employee names and departments, group employees by department.
53. **Shopping Cart:** Store product names and prices or quantities, then calculate the cart total.
54. **Two-Dictionary Comparison:** Compare two dictionaries and report common keys, keys unique to each dictionary, and keys whose values differ.

---

## 16. Interview and Revision Questions

1. What is a dictionary in Python?
2. How is a dictionary different from a list?
3. Are dictionaries mutable or immutable?
4. Are dictionary keys unique?
5. Can dictionary values be duplicated?
6. What types of objects can be used as dictionary keys?
7. Why can't a list be used as a dictionary key?
8. What is the difference between `{}` and `set()`?
9. What happens when you access a missing key using square brackets?
10. What is the difference between `get()` and square-bracket access?
11. Does `get()` insert a missing key?
12. What is the difference between `get()` and `setdefault()`?
13. What does `update()` do?
14. What does `update()` return?
15. What is the difference between `pop()` and `popitem()`?
16. What is the difference between `del` and `clear()`?
17. What do `keys()`, `values()`, and `items()` return?
18. What is a dictionary view object?
19. How do you iterate over keys and values together?
20. What does the `in` operator check when used with a dictionary?
21. What is a nested dictionary?
22. How do you access a value inside a nested dictionary?
23. How can you safely access a nested key?
24. What is a shallow copy?
25. What is the purpose of `dict.fromkeys()`?
26. What issue can occur when `fromkeys()` receives a mutable default value?
27. What happens if a dictionary is modified while iterating over it?
28. How can a dictionary be used to count word frequency?
29. How can you calculate the total of all numeric dictionary values?
30. When would you choose a dictionary instead of a list or tuple?

---

## 17. Quick Revision Summary

- A dictionary stores data as key-value pairs.
- Create dictionaries with `{}` or `dict()`.
- Keys must be unique and hashable; values can be any type.
- Dictionaries are mutable and preserve insertion order.
- `dictionary[key]` accesses a required key and raises `KeyError` if it is missing.
- `get(key, default)` retrieves safely without inserting a missing key.
- Assignment inserts a new key or updates an existing key.
- `update()` inserts or replaces multiple entries and returns `None`.
- `del`, `pop()`, `popitem()`, and `clear()` remove entries in different ways.
- `keys()`, `values()`, and `items()` provide dynamic views.
- `setdefault()` retrieves a value and inserts a default if the key is absent.
- `copy()` creates a shallow copy.
- `fromkeys()` creates a dictionary from keys with a shared initial value.
- Iterating directly over a dictionary yields its keys.
- `items()` is useful when both keys and values are required.
- Nested dictionaries represent structured records.
- Dictionaries are useful for registers, inventories, contact books, grouping, and frequency counting.

### Important Methods at a Glance

| Method | Main purpose | Return value |
|---|---|---|
| `keys()` | Get a view of keys | `dict_keys` |
| `values()` | Get a view of values | `dict_values` |
| `items()` | Get a view of key-value pairs | `dict_items` |
| `get(key, default)` | Safely retrieve a value | Value or default |
| `update(other)` | Insert/update multiple pairs | `None` |
| `setdefault(key, default)` | Retrieve or initialize a key | Existing or default value |
| `pop(key, default)` | Remove a specified key | Removed value or default |
| `popitem()` | Remove last inserted pair | `(key, value)` tuple |
| `clear()` | Remove all entries | `None` |
| `copy()` | Create a shallow copy | New dictionary |
| `fromkeys(keys, value)` | Create dictionary from keys | New dictionary |

---

