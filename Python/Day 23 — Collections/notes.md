# Day 23 — collections

## 1. Introduction

Python's `collections` module provides specialized container data types that extend the capabilities of built-in types such as lists, tuples, and dictionaries.

The built-in containers are useful for most everyday programming tasks. However, some problems require additional behavior, such as:

- Counting how many times each value appears.
- Creating dictionaries with automatic default values.
- Maintaining a queue where items are added at one end and removed from the other.
- Storing records with named fields.
- Managing multiple dictionaries as one combined view.

The `collections` module provides tools for these situations.

```python
import collections
```

You can also import individual classes:

```python
from collections import Counter, defaultdict, deque, namedtuple, ChainMap
```

This day focuses on the most useful `collections` types:

1. `Counter`
2. `defaultdict`
3. `deque`
4. `namedtuple`
5. `ChainMap`
6. `UserDict`, `UserList`, and `UserString`

---

## 2. `Counter`

### 2.1 What is Counter?

`Counter` is a dictionary subclass designed for counting hashable objects.

It stores each unique item as a key and its count as the corresponding value.

Without `Counter`, you might count elements manually:

```python
items = ["apple", "banana", "apple", "orange", "banana", "apple"]

counts = {}

for item in items:
    if item not in counts:
        counts[item] = 1
    else:
        counts[item] += 1

print(counts)
```

Using `Counter`:

```python
from collections import Counter

items = ["apple", "banana", "apple", "orange", "banana", "apple"]

counts = Counter(items)
print(counts)
```

Possible output:

```text
Counter({'apple': 3, 'banana': 2, 'orange': 1})
```

### 2.2 Creating a Counter

A `Counter` can be created from an iterable, a mapping, or keyword arguments.

**From an iterable:**

```python
from collections import Counter

letters = Counter("banana")
print(letters)
```

**From a mapping:**

```python
counts = Counter({"apple": 3, "banana": 2})
print(counts)
```

**Using keyword arguments:**

```python
counts = Counter(red=4, blue=2, green=3)
print(counts)
```

A `Counter` can count any hashable object, not only strings.

### 2.3 Accessing counts

Access an item using its key:

```python
from collections import Counter

counts = Counter(["red", "blue", "red"])

print(counts["red"])    # 2
print(counts["blue"])   # 1
print(counts["green"])  # 0
```

Unlike a normal dictionary, accessing a missing key in a `Counter` returns `0` instead of raising `KeyError`.

This behavior makes counting convenient.

### 2.4 Updating a Counter

Use `update()` to add counts from another iterable or mapping.

```python
from collections import Counter

counts = Counter(["apple", "banana", "apple"])

counts.update(["banana", "orange", "apple"])

print(counts)
```

You can also update using a mapping:

```python
counts.update({"apple": 2, "grape": 4})
```

`update()` adds to existing counts; it does not replace them.

### 2.5 Subtracting counts

Use `subtract()` to subtract counts.

```python
from collections import Counter

counts = Counter({"apple": 5, "banana": 3})

counts.subtract({"apple": 2, "banana": 1})

print(counts)
```

Unlike some Counter arithmetic operations, `subtract()` retains zero and negative counts.

### 2.6 `most_common(n)`

Returns the `n` most common elements and their counts, ordered from most common to least common.

**Syntax:**

```python
counter.most_common(n=None)
```

- `n`: optional number of results.
- If omitted or `None`, returns all elements in frequency order.
- **Return value:** list of `(element, count)` pairs.

```python
from collections import Counter

marks = [80, 90, 80, 70, 90, 80, 60]

counts = Counter(marks)

print(counts.most_common(2))
```

Possible output:

```text
[(80, 3), (90, 2)]
```

### 2.7 `elements()`

Returns an iterator that repeats each element according to its positive count.

```python
from collections import Counter

counts = Counter({"apple": 3, "banana": 2, "orange": 0})

print(list(counts.elements()))
```

Possible output:

```text
['apple', 'apple', 'apple', 'banana', 'banana']
```

Zero and negative counts are ignored.

### 2.8 `total()`

Returns the sum of all counts.

```python
from collections import Counter

counts = Counter(["a", "b", "a", "c", "a"])

print(counts.total())  # 5
```

`total()` was introduced in Python 3.10.

### 2.9 Deleting and setting counts

A count can be changed directly:

```python
counts = Counter(["apple", "apple", "banana"])

counts["apple"] = 5
counts["banana"] = 0
```

To remove a key entirely:

```python
del counts["banana"]
```

Setting a count to zero does not automatically delete the key.

### 2.10 Counter arithmetic

Counters support several multiset operations.

```python
from collections import Counter

first = Counter(a=4, b=2)
second = Counter(a=1, b=3, c=2)

print(first + second)
print(first - second)
print(first & second)
print(first | second)
```

The operations are:

| Operator | Meaning |
|---|---|
| `+` | Adds corresponding counts |
| `-` | Subtracts counts and keeps only positive results |
| `&` | Intersection: minimum count for each element |
| `|` | Union: maximum count for each element |

These arithmetic operations discard zero and negative counts from their results.

### 2.11 Practical Counter example: word frequency

```python
from collections import Counter

text = "python is easy and python is powerful"

words = text.split()
word_counts = Counter(words)

print("All word counts:", word_counts)
print("Most common word:", word_counts.most_common(1))
```

This is useful in text analysis, log analysis, and simple data exploration.

### 2.12 When should you use Counter?

Use `Counter` when you need to:

- Count word frequencies.
- Count repeated values in a list.
- Find the most common items.
- Compare the frequency of elements in two datasets.
- Build simple frequency tables.

---

## 3. `defaultdict`

### 3.1 What is defaultdict?

`defaultdict` is a dictionary subclass that automatically creates a default value when a missing key is accessed.

In a normal dictionary, accessing a missing key raises `KeyError`.

```python
data = {}

# data["python"].append("beginner")  # Raises KeyError
```

You can solve this using a condition:

```python
data = {}

if "python" not in data:
    data["python"] = []

data["python"].append("beginner")
```

With `defaultdict`:

```python
from collections import defaultdict

data = defaultdict(list)

data["python"].append("beginner")

print(data)
```

The missing key automatically receives an empty list.

### 3.2 Syntax and default factory

**Syntax:**

```python
defaultdict(default_factory=None, /, ...)
```

The `default_factory` is a callable that creates the default value.

Common factories include:

| Factory | Default value |
|---|---|
| `int` | `0` |
| `list` | `[]` |
| `set` | `set()` |
| `dict` | `{}` |
| `str` | `""` |

Example:

```python
from collections import defaultdict

counts = defaultdict(int)
groups = defaultdict(list)
unique_values = defaultdict(set)
```

When a missing key is accessed, the factory is called with no arguments, and its returned value is stored for that key.

### 3.3 `defaultdict(int)` for counting

```python
from collections import defaultdict

counts = defaultdict(int)

items = ["apple", "banana", "apple", "orange", "banana", "apple"]

for item in items:
    counts[item] += 1

print(dict(counts))
```

`int()` returns `0`, so the first increment works without checking whether the key exists.

For simple frequency counting, `Counter` is often more direct. `defaultdict(int)` is useful when you need custom counting logic alongside other operations.

### 3.4 `defaultdict(list)` for grouping

```python
from collections import defaultdict

students = [
    ("Asha", "Computer Science"),
    ("Ravi", "Mechanical"),
    ("Meera", "Computer Science"),
    ("Kabir", "Mechanical"),
]

departments = defaultdict(list)

for name, department in students:
    departments[department].append(name)

print(dict(departments))
```

Possible output:

```text
{
    'Computer Science': ['Asha', 'Meera'],
    'Mechanical': ['Ravi', 'Kabir']
}
```

### 3.5 `defaultdict(set)` for unique grouping

```python
from collections import defaultdict

student_courses = defaultdict(set)

records = [
    ("Asha", "Python"),
    ("Asha", "SQL"),
    ("Asha", "Python"),
    ("Ravi", "Java"),
]

for student, course in records:
    student_courses[student].add(course)

print(dict(student_courses))
```

A set automatically removes duplicate courses.

### 3.6 Custom default factory

You can use a custom function to create default values.

```python
from collections import defaultdict

def default_message():
    return "Not available"

data = defaultdict(default_message)

print(data["status"])
```

You can also use a lambda:

```python
data = defaultdict(lambda: "Unknown")
```

### 3.7 Important behavior: accessing a missing key changes the dictionary

A missing key is inserted when accessed through `[]`.

```python
from collections import defaultdict

data = defaultdict(list)

print(data["new_key"])
print(data)
```

The dictionary now contains `"new_key": []`.

By contrast, `get()` does not invoke the default factory or insert a missing key:

```python
data = defaultdict(list)

print(data.get("missing"))
print(data)
```

This distinction is important when you want to check for a value without modifying the dictionary.

### 3.8 What happens when no factory is supplied?

```python
from collections import defaultdict

data = defaultdict()

# data["missing"]  # Raises KeyError
```

If `default_factory` is `None`, missing-key access behaves like a normal dictionary.

### 3.9 When should you use defaultdict?

Use it when you frequently build:

- Groups of values by category.
- Lists of records for each key.
- Sets of unique values for each key.
- Nested dictionary structures.
- Custom accumulators.

---

## 4. `deque`

### 4.1 What is deque?

`deque` means **double-ended queue**.

It is a container that supports efficient insertion and removal from both ends.

A list supports efficient appending and popping at the end, but inserting or removing at the beginning can require shifting many elements.

A deque is designed for efficient operations at both ends.

```python
from collections import deque

items = deque([10, 20, 30])
print(items)
```

### 4.2 Creating a deque

```python
from collections import deque

first = deque()
second = deque([1, 2, 3])
third = deque("python")
```

A deque can be created from any iterable.

### 4.3 `append(x)`

Adds an element to the right end.

```python
items = deque([10, 20])
items.append(30)

print(items)
```

### 4.4 `appendleft(x)`

Adds an element to the left end.

```python
items = deque([10, 20])
items.appendleft(5)

print(items)
```

### 4.5 `pop()`

Removes and returns the rightmost element.

```python
items = deque([10, 20, 30])

value = items.pop()

print(value)  # 30
print(items)
```

Calling `pop()` on an empty deque raises `IndexError`.

### 4.6 `popleft()`

Removes and returns the leftmost element.

```python
items = deque([10, 20, 30])

value = items.popleft()

print(value)  # 10
print(items)
```

This is one of the main advantages of deque over a list when implementing queues.

### 4.7 `extend(iterable)` and `extendleft(iterable)`

- `extend(iterable)` adds values to the right end.
- `extendleft(iterable)` adds values to the left end.

```python
items = deque([10, 20])

items.extend([30, 40])
print(items)

items.extendleft([1, 2])
print(items)
```

Important: `extendleft()` adds each item to the left, so the order of the supplied iterable is reversed in the resulting left section.

For example, extending left with `[1, 2]` places `2` before `1`.

### 4.8 `rotate(n=1)`

Rotates the deque by `n` steps.

- Positive `n`: rotates to the right.
- Negative `n`: rotates to the left.

```python
items = deque([1, 2, 3, 4, 5])

items.rotate(2)
print(items)  # deque([4, 5, 1, 2, 3])

items.rotate(-1)
print(items)  # deque([5, 1, 2, 3, 4])
```

Rotation is useful in circular queues and turn-based processing.

### 4.9 `maxlen`: bounded deque

A deque can have a maximum length.

```python
from collections import deque

recent = deque(maxlen=3)

recent.append(10)
recent.append(20)
recent.append(30)
recent.append(40)

print(recent)
```

Possible output:

```text
deque([20, 30, 40], maxlen=3)
```

When a bounded deque is full, adding an element at one end automatically discards an element from the opposite end.

This is useful for:

- Keeping the latest N records.
- Recent activity history.
- Sliding windows.
- Limited-size buffers.

If `maxlen` is zero, the deque stores no elements.

### 4.10 `remove(value)`

Removes the first occurrence of a value.

```python
items = deque([10, 20, 30, 20])
items.remove(20)

print(items)
```

If the value is not present, it raises `ValueError`.

### 4.11 `count(value)`, `index(value)`, and `clear()`

```python
items = deque([10, 20, 10, 30])

print(items.count(10))  # 2
print(items.index(20))  # 1

items.clear()
print(items)
```

- `count(value)`: counts occurrences.
- `index(value)`: returns the index of the first occurrence.
- `clear()`: removes all elements.

### 4.12 `deque` as a queue

A queue follows **FIFO**: First In, First Out.

The first item added is the first item removed.

```python
from collections import deque

queue = deque()

queue.append("Task 1")
queue.append("Task 2")
queue.append("Task 3")

while queue:
    task = queue.popleft()
    print("Processing:", task)
```

### 4.13 `deque` as a stack

A stack follows **LIFO**: Last In, First Out.

The last item added is the first item removed.

```python
from collections import deque

stack = deque()

stack.append("Page 1")
stack.append("Page 2")
stack.append("Page 3")

while stack:
    page = stack.pop()
    print("Returning to:", page)
```

A list is also a good choice for a basic stack. A deque is especially useful when you need operations at both ends.

### 4.14 When should you use deque?

Use deque for:

- Queues and task processing.
- Double-ended queues.
- Sliding-window algorithms.
- Recent-item history.
- Efficient appends and pops at both ends.
- Round-robin or circular processing.

For fast random indexing in the middle of a sequence, a list is generally more suitable.

---

## 5. `namedtuple`

### 5.1 What is namedtuple?

`namedtuple` creates tuple subclasses whose fields can be accessed by name as well as by position.

A normal tuple stores values by position:

```python
student = ("Vivek", 21, "Computer Science")

print(student[0])
print(student[1])
print(student[2])
```

The meaning of each index may not be obvious.

With `namedtuple`:

```python
from collections import namedtuple

Student = namedtuple("Student", ["name", "age", "department"])

student = Student("Vivek", 21, "Computer Science")

print(student.name)
print(student.age)
print(student.department)
```

Named fields make the code easier to read.

### 5.2 Creating a namedtuple type

**Syntax:**

```python
namedtuple(typename, field_names, *, rename=False, defaults=None, module=None)
```

- `typename`: name of the new tuple subclass.
- `field_names`: field names, provided as a list, tuple, or supported string format.
- `rename`: if `True`, invalid or duplicate field names are automatically renamed.
- `defaults`: optional default values for the rightmost fields.
- `module`: optional module name.
- **Return value:** a new tuple subclass.

Example:

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])

point = Point(10, 20)

print(point)
print(point.x)
print(point.y)
```

### 5.3 Accessing fields

Fields can be accessed by name or index.

```python
student = Student("Asha", 20, "IT")

print(student.name)
print(student[0])
```

Namedtuple instances are immutable, like ordinary tuples.

```python
# student.age = 22  # Raises AttributeError
```

### 5.4 Namedtuple with default values

Default values apply to the rightmost fields.

```python
from collections import namedtuple

Employee = namedtuple(
    "Employee",
    ["name", "department", "city"],
    defaults=["Not assigned"]
)

employee = Employee("Ravi", "IT")

print(employee)
```

Here, `city` receives the default value.

If you need defaults for more fields, provide the corresponding number of rightmost defaults.

### 5.5 `_make(iterable)`

Creates a namedtuple instance from an iterable.

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])

point = Point._make([10, 20])

print(point)
```

### 5.6 `_asdict()`

Returns the namedtuple fields as a dictionary.

```python
student = Student("Meera", 21, "Computer Science")

print(student._asdict())
```

### 5.7 `_replace(**kwargs)`

Returns a new instance with selected fields replaced. The original instance remains unchanged.

```python
student = Student("Asha", 20, "IT")

updated_student = student._replace(age=21)

print(student)
print(updated_student)
```

### 5.8 `_fields`

Returns a tuple containing the field names.

```python
print(Student._fields)
```

### 5.9 When should you use namedtuple?

Use `namedtuple` when:

- You need a lightweight record with named fields.
- You want tuple immutability.
- You want to access values by both name and position.
- You do not need complex custom behavior.

For more advanced record types, Python's `dataclasses` module is often a better choice. Dataclasses are covered later in this roadmap.

---

## 6. `ChainMap`

### 6.1 What is ChainMap?

`ChainMap` groups multiple dictionaries or mappings into one combined view.

It searches the mappings in order. If a key exists in more than one mapping, the value from the first mapping is used.

```python
from collections import ChainMap

defaults = {"theme": "light", "language": "English"}
user_settings = {"theme": "dark"}

settings = ChainMap(user_settings, defaults)

print(settings["theme"])     # dark
print(settings["language"])  # English
```

The user's settings override the defaults.

### 6.2 Creating a ChainMap

```python
ChainMap(mapping1, mapping2, mapping3, ...)
```

The mappings are searched from first to last.

```python
from collections import ChainMap

first = {"a": 1, "b": 2}
second = {"b": 20, "c": 3}
third = {"d": 4}

combined = ChainMap(first, second, third)

print(combined["b"])  # 2
print(combined["c"])  # 3
```

### 6.3 Accessing values

You can access values using keys, just like a dictionary.

```python
print(combined["a"])
print(combined.get("d"))
```

A missing key raises `KeyError` when accessed using square brackets.

### 6.4 Updating a ChainMap

Assignments and deletions operate on the first mapping only.

```python
from collections import ChainMap

defaults = {"theme": "light", "language": "English"}
user = {"theme": "dark"}

settings = ChainMap(user, defaults)

settings["language"] = "Marathi"

print(user)
print(defaults)
```

The new `language` value is stored in the first mapping, `user`.

If a key exists only in a later mapping, assigning to that key creates or updates it in the first mapping rather than changing the later mapping.

### 6.5 `maps` attribute

The `maps` attribute exposes the list of underlying mappings.

```python
print(settings.maps)
```

The list is ordered by lookup priority.

### 6.6 `new_child(m=None)`

Creates a new ChainMap with a new mapping at the front.

```python
from collections import ChainMap

base = ChainMap({"theme": "light"}, {"language": "English"})

temporary = base.new_child({"theme": "dark"})

print(temporary["theme"])
print(base["theme"])
```

This is useful for temporary overrides or nested configuration scopes.

### 6.7 `parents`

Returns a new ChainMap that excludes the first mapping.

```python
print(temporary.parents)
```

This can be useful when moving back to a parent configuration scope.

### 6.8 When should you use ChainMap?

Use it for:

- Configuration layers.
- Default settings and user overrides.
- Nested scopes.
- Temporary configuration changes.
- Combining dictionaries without copying them into a new dictionary.

Remember that `ChainMap` holds references to the original mappings. Changes to those mappings can be reflected in the combined view.

---

## 7. Wrapper Classes: `UserDict`, `UserList`, and `UserString`

The `collections` module provides wrapper classes that make it easier to create customized container types.

### 7.1 `UserDict`

`UserDict` wraps a dictionary and is useful as a base class when creating a customized dictionary.

```python
from collections import UserDict

class UpperCaseDict(UserDict):
    def __setitem__(self, key, value):
        super().__setitem__(key.upper(), value)

data = UpperCaseDict()

data["name"] = "Vivek"
print(data)
```

The overridden method converts keys to uppercase before storing them.

### 7.2 `UserList`

`UserList` wraps a list and can be subclassed to customize list behavior.

```python
from collections import UserList

class PositiveList(UserList):
    def append(self, value):
        if value > 0:
            super().append(value)

numbers = PositiveList()

numbers.append(10)
numbers.append(-5)

print(numbers)
```

Only positive values are added by this custom `append()` method.

### 7.3 `UserString`

`UserString` wraps a string and can be subclassed to customize string behavior.

```python
from collections import UserString

class CustomString(UserString):
    def shout(self):
        return self.data.upper() + "!"

message = CustomString("hello")

print(message.shout())
```

These wrapper classes are useful when you need to extend container behavior. For ordinary programs, built-in types are usually sufficient.

---

## 8. Choosing the Right Collection

| Requirement | Suitable type | Reason |
|---|---|---|
| Count occurrences | `Counter` | Built-in frequency counting |
| Group values by key | `defaultdict(list)` | Creates lists automatically |
| Store unique grouped values | `defaultdict(set)` | Avoids duplicates |
| Queue processing | `deque` | Efficient removal from left |
| Stack processing | `list` or `deque` | Efficient append and pop |
| Keep recent N items | `deque(maxlen=N)` | Automatically discards older items |
| Immutable named records | `namedtuple` | Named fields with tuple behavior |
| Layered dictionary lookup | `ChainMap` | Searches multiple mappings |
| Customized dictionary | `UserDict` | Convenient wrapper for subclassing |
| Customized list | `UserList` | Convenient wrapper for subclassing |
| Customized string | `UserString` | Convenient wrapper for subclassing |

---

## 9. Practical Examples

### 9.1 Word frequency analyzer using Counter

```python
from collections import Counter

text = """
Python is easy to learn.
Python is useful for automation.
Python is popular for data analysis.
"""

words = text.lower().replace(".", "").split()

frequency = Counter(words)

print("Word frequency:")
for word, count in frequency.most_common():
    print(word, ":", count)

print("Top three:", frequency.most_common(3))
```

This program normalizes text to lowercase, separates words, counts occurrences, and displays the most common words.

### 9.2 Student grouping using defaultdict

```python
from collections import defaultdict

students = [
    ("Asha", "CS"),
    ("Ravi", "IT"),
    ("Meera", "CS"),
    ("Kabir", "IT"),
    ("Neha", "CS"),
]

groups = defaultdict(list)

for name, department in students:
    groups[department].append(name)

for department, members in groups.items():
    print(department, ":", members)
```

### 9.3 Task queue using deque

```python
from collections import deque

tasks = deque()

tasks.append("Read file")
tasks.append("Process data")
tasks.append("Save output")

while tasks:
    current_task = tasks.popleft()
    print("Executing:", current_task)
```

The first task added is processed first.

### 9.4 Recent activity history using bounded deque

```python
from collections import deque

recent_actions = deque(maxlen=5)

actions = [
    "Login",
    "Open dashboard",
    "View report",
    "Download file",
    "Update profile",
    "Logout",
]

for action in actions:
    recent_actions.append(action)

print("Recent actions:")
for action in recent_actions:
    print(action)
```

Only the latest five actions are retained.

### 9.5 Configuration overrides using ChainMap

```python
from collections import ChainMap

default_config = {
    "theme": "light",
    "language": "English",
    "notifications": True,
}

user_config = {
    "theme": "dark",
}

environment_config = {
    "language": "Marathi",
}

config = ChainMap(user_config, environment_config, default_config)

print("Theme:", config["theme"])
print("Language:", config["language"])
print("Notifications:", config["notifications"])
```

The first mapping containing a key determines the returned value.

### 9.6 Employee records using namedtuple

```python
from collections import namedtuple

Employee = namedtuple("Employee", ["employee_id", "name", "department", "salary"])

employees = [
    Employee(101, "Asha", "IT", 45000),
    Employee(102, "Ravi", "HR", 40000),
    Employee(103, "Meera", "IT", 50000),
]

for employee in employees:
    print(
        employee.employee_id,
        employee.name,
        employee.department,
        employee.salary
    )
```

---

## 10. Common Mistakes

### Mistake 1: Expecting a missing Counter key to raise KeyError

```python
from collections import Counter

counts = Counter()

print(counts["missing"])  # 0
```

A missing Counter key returns zero.

### Mistake 2: Assuming `Counter.update()` replaces counts

`update()` adds to existing counts.

```python
counts = Counter(a=2)
counts.update({"a": 3})

print(counts["a"])  # 5
```

### Mistake 3: Confusing `Counter.subtract()` with Counter subtraction

`subtract()` can retain zero and negative counts. The `-` operator keeps only positive results.

### Mistake 4: Accidentally inserting a defaultdict key

Square-bracket access creates a missing key.

```python
data = defaultdict(list)
value = data["new"]
```

Use `get()` if you want to inspect a missing key without inserting it.

### Mistake 5: Assuming deque indexing is as efficient as list indexing

Deque is optimized for operations at both ends. Lists are generally more suitable for frequent random access by index.

### Mistake 6: Forgetting that `extendleft()` reverses the supplied order

```python
items = deque([3, 4])
items.extendleft([1, 2])

print(items)  # deque([2, 1, 3, 4])
```

### Mistake 7: Expecting a bounded deque to reject new values

When a bounded deque is full, adding a new value discards an item from the opposite end.

### Mistake 8: Trying to modify a namedtuple

Namedtuple instances are immutable. Use `_replace()` to create a modified copy.

### Mistake 9: Assuming ChainMap merges dictionaries into a new independent dictionary

ChainMap provides a combined lookup view and retains references to the original mappings. Assignments and deletions operate on the first mapping.

### Mistake 10: Assuming all collections are interchangeable

Choose a collection based on the operations and behavior you need, not simply because it can store multiple values.

---

## 11. Best Practices

1. Use `Counter` instead of manually writing frequency-counting loops when its behavior fits the task.
2. Use `most_common()` to retrieve frequently occurring elements.
3. Use `defaultdict(list)` for grouping and `defaultdict(set)` when duplicates should be removed.
4. Remember that accessing a missing `defaultdict` key creates it.
5. Use `deque` for frequent additions and removals at both ends.
6. Use `deque(maxlen=N)` for a bounded history or recent-items buffer.
7. Use a list for general sequence storage and frequent random indexing.
8. Use `namedtuple` for lightweight immutable records with named fields.
9. Consider dataclasses when records need richer features or mutability.
10. Use `ChainMap` for layered configuration and lookup precedence.
11. Remember that ChainMap assignments affect its first mapping.
12. Subclass `UserDict`, `UserList`, or `UserString` when you need to customize container behavior.
13. Avoid adding complexity with specialized containers when a built-in list or dictionary is already clear and efficient.

---

## 12. Quick Reference

### Counter

| Method or operation | Purpose |
|---|---|
| `Counter(iterable)` | Count occurrences |
| `counter[key]` | Get count; missing keys return zero |
| `update(iterable_or_mapping)` | Add counts |
| `subtract(iterable_or_mapping)` | Subtract counts, retaining zero and negative values |
| `most_common(n)` | Return most frequent items |
| `elements()` | Iterate over elements according to positive counts |
| `total()` | Sum all counts |
| `+` | Add counts |
| `-` | Subtract and retain positive counts |
| `&` | Minimum counts |
| `\|` | Maximum counts |

### defaultdict

| Feature | Purpose |
|---|---|
| `defaultdict(list)` | Default empty list |
| `defaultdict(int)` | Default zero |
| `defaultdict(set)` | Default empty set |
| `defaultdict(dict)` | Default empty dictionary |
| `defaultdict(factory)` | Use a custom zero-argument callable |
| `get(key)` | Read without invoking the default factory |

### deque

| Method or attribute | Purpose |
|---|---|
| `append(x)` | Add right |
| `appendleft(x)` | Add left |
| `pop()` | Remove right |
| `popleft()` | Remove left |
| `extend(iterable)` | Add multiple values on right |
| `extendleft(iterable)` | Add multiple values on left |
| `rotate(n)` | Rotate elements |
| `remove(value)` | Remove first matching value |
| `count(value)` | Count occurrences |
| `index(value)` | Find first index |
| `clear()` | Remove all values |
| `maxlen` | Maximum length, if bounded |

### namedtuple

| Feature | Purpose |
|---|---|
| `namedtuple()` | Create a named tuple type |
| `instance.field` | Access by field name |
| `instance[index]` | Access by position |
| `_make(iterable)` | Create instance from iterable |
| `_asdict()` | Convert fields to a dictionary |
| `_replace(**kwargs)` | Return modified copy |
| `_fields` | Get field names |

### ChainMap

| Feature | Purpose |
|---|---|
| `ChainMap(*maps)` | Combine mappings for lookup |
| `maps` | Access underlying mappings |
| `new_child(m)` | Add a mapping at the front |
| `parents` | View without the first mapping |
| Key lookup | Search mappings from first to last |
| Assignment | Write to the first mapping |

---

## 13. Practical Tasks for Day 23

Complete these tasks in your `practice.py` file. Try to implement each program yourself before looking up a solution.

### Task 1: Word Frequency Counter

Create a program that:

- Accepts a paragraph from the user.
- Converts the text to lowercase.
- Removes or handles basic punctuation.
- Counts each word using `Counter`.
- Displays all word counts.
- Displays the five most common words.

Concepts: `Counter`, `most_common()`, strings, dictionaries.

### Task 2: Student Marks Frequency Analyzer

Create a program that:

- Accepts marks for multiple students.
- Counts how many students received each mark.
- Displays marks in frequency order.
- Displays the most common mark.
- Handles ties appropriately.

Concepts: `Counter`, `most_common()`, `multimode()` from Day 22.

### Task 3: Inventory Frequency Manager

Create a program that:

- Accepts a list of product names.
- Counts how many times each product appears.
- Allows new stock entries to be added.
- Allows counts to be subtracted when items are sold.
- Displays products and their current counts.
- Identifies products with the highest counts.

Concepts: `Counter`, `update()`, `subtract()`, `most_common()`.

### Task 4: Department-wise Student Grouping

Create a program that:

- Accepts student names and department names.
- Groups students by department.
- Displays each department and its students.
- Allows new students to be added.
- Uses `defaultdict(list)`.

Concepts: `defaultdict`, lists, loops, input validation.

### Task 5: Unique Course Mapping

Create a program that:

- Accepts student-course records.
- Groups courses by student.
- Prevents duplicate course entries.
- Displays each student's unique courses.

Concepts: `defaultdict(set)`, sets, iteration.

### Task 6: Task Queue Simulator

Create a program that:

- Accepts tasks from the user.
- Adds tasks to a queue.
- Processes tasks in FIFO order.
- Allows the user to view pending tasks.
- Stops when the queue is empty or the user exits.

Concepts: `deque`, `append()`, `popleft()`.

### Task 7: Recent Activity Tracker

Create a program that:

- Stores the latest five user activities.
- Adds a new activity whenever the user performs an action.
- Automatically removes older activities when the limit is exceeded.
- Displays the recent activity history.

Concepts: `deque(maxlen=5)`.

### Task 8: Browser History Simulator

Create a simple browser-history program that:

- Adds visited pages.
- Moves backward through history.
- Moves forward through history.
- Displays the current page.
- Handles empty history safely.

Extension: Use two deques to manage backward and forward navigation.

Concepts: `deque`, `append()`, `pop()`, `appendleft()`, state management.

### Task 9: Employee Record Manager

Create a program using `namedtuple` that:

- Defines employee records with ID, name, department, and salary.
- Stores multiple employee records.
- Displays employee details using named fields.
- Searches employees by department.
- Uses `_replace()` to create an updated employee record.

Concepts: `namedtuple`, `_make()`, `_asdict()`, `_replace()`.

### Task 10: Layered Configuration Manager

Create a program that:

- Defines default application settings.
- Defines environment-specific settings.
- Defines user-specific settings.
- Combines them using `ChainMap`.
- Displays the final effective settings.
- Allows temporary overrides using `new_child()`.

Concepts: `ChainMap`, lookup precedence, mappings.

---

## 14. Independent Practice Questions

These questions are for additional practice. Implement them independently in `practice.py` or in separate files inside the Day 23 folder.

### Beginner

1. Create a Counter from a list of five different values.
2. Count the frequency of each character in a string.
3. Count the frequency of each word in a sentence.
4. Display the three most common elements in a list.
5. Use `elements()` to reconstruct a list from a Counter.
6. Use `total()` to find the total number of counted elements.
7. Create a `defaultdict(int)` and count numbers in a list.
8. Create a `defaultdict(list)` and group names by their first letter.
9. Create a deque and add elements to both ends.
10. Remove elements from both ends of a deque.
11. Rotate a deque to the right and left.
12. Create a namedtuple for a book with title, author, and price.
13. Convert a namedtuple instance into a dictionary.
14. Create a ChainMap from two dictionaries and retrieve values.

### Intermediate

15. Build a word-frequency analyzer using `Counter`.
16. Find common and uncommon elements in two Counters.
17. Compare `Counter.subtract()` with the `-` operator.
18. Build a product inventory using Counter.
19. Group employees by department using `defaultdict(list)`.
20. Group student subjects using `defaultdict(set)`.
21. Build a task queue using deque.
22. Build a stack using deque.
23. Maintain the last ten user activities using a bounded deque.
24. Implement a round-robin sequence using `rotate()`.
25. Create a namedtuple with default values.
26. Use `_replace()` to update selected fields in a namedtuple.
27. Build a configuration system using ChainMap.
28. Demonstrate how ChainMap assignment affects the first mapping.
29. Demonstrate the difference between `defaultdict[key]` and `defaultdict.get(key)`.
30. Create a custom dictionary by subclassing `UserDict`.

### Advanced

31. Build a text analyzer that reports total words, unique words, and the top ten words.
32. Compare word frequencies between two paragraphs using Counter operations.
33. Build a voting system that counts votes and identifies winners, including ties.
34. Create a shopping-cart inventory manager using Counter.
35. Implement a sliding-window buffer using `deque(maxlen=...)`.
36. Build browser backward and forward navigation using two deques.
37. Implement a queue with a maximum capacity and appropriate full-queue behavior.
38. Create a custom list class using `UserList` that accepts only positive numbers.
39. Create a custom string wrapper using `UserString` with additional methods.
40. Build a layered configuration system with defaults, environment settings, user settings, and temporary overrides.

---

## 15. Interview and Revision Questions

1. What is the purpose of Python's `collections` module?
2. What is the difference between a list and a Counter?
3. How does Counter handle a missing key?
4. What is the purpose of `Counter.update()`?
5. What is the difference between `Counter.update()` and `Counter.subtract()`?
6. What does `most_common()` return?
7. What does `elements()` return?
8. What is the purpose of `Counter.total()`?
9. What is the difference between Counter subtraction using `subtract()` and the `-` operator?
10. What is a multiset?
11. What is `defaultdict`?
12. What is a default factory?
13. What happens when a missing key is accessed in a `defaultdict`?
14. What is the difference between `defaultdict[key]` and `defaultdict.get(key)`?
15. Why is `defaultdict(list)` useful for grouping?
16. How can `defaultdict(set)` help prevent duplicates?
17. What is a deque?
18. What does double-ended queue mean?
19. What is the difference between `append()` and `appendleft()`?
20. What is the difference between `pop()` and `popleft()`?
21. Why is deque suitable for implementing a queue?
22. What is FIFO?
23. What is LIFO?
24. What does `rotate()` do?
25. What is the purpose of `maxlen`?
26. What happens when a bounded deque is full and a new item is appended?
27. What is the difference between a list and a deque?
28. What is `namedtuple`?
29. How is a namedtuple different from a normal tuple?
30. Are namedtuple instances mutable?
31. What does `_asdict()` return?
32. What does `_replace()` do?
33. What is the purpose of `_fields`?
34. What is ChainMap?
35. How does ChainMap resolve duplicate keys?
36. Where are new assignments stored in a ChainMap?
37. What does `new_child()` do?
38. Does ChainMap create independent copies of its mappings?
39. What are `UserDict`, `UserList`, and `UserString`?
40. When would you choose a specialized collection instead of a built-in container?

---

## 16. Quick Summary

- The `collections` module provides specialized container types.
- `Counter` counts occurrences of hashable elements and supports frequency operations.
- `most_common()` returns the most frequent elements.
- `defaultdict` automatically creates values for missing keys using a default factory.
- `defaultdict(list)` is useful for grouping; `defaultdict(set)` is useful for unique grouping.
- `deque` supports efficient operations at both ends.
- `deque` can implement FIFO queues and LIFO stacks.
- `deque(maxlen=N)` maintains a bounded collection of recent values.
- `namedtuple` creates immutable tuple records with named fields.
- `_asdict()` converts a namedtuple to a dictionary, while `_replace()` creates a modified copy.
- `ChainMap` combines multiple mappings into a lookup view with priority order.
- ChainMap assignments and deletions affect the first mapping.
- `UserDict`, `UserList`, and `UserString` support customized container classes.
- Select the collection that matches the operations and behavior required by your program.

**Most important concepts:** Understand when to use `Counter`, `defaultdict`, and `deque`. These three types are especially useful in everyday Python programming and problem-solving.
