# Day 24 — itertools and functools

## 1. Introduction

Python provides two powerful standard-library modules for working with iterables and functions:

- `itertools` — provides memory-efficient tools for creating, combining, filtering, and processing iterators.
- `functools` — provides tools for working with functions, including function caching, partial function application, decorators, and function composition patterns.

```python
import itertools
import functools
```

Both modules are part of Python's standard library.

These modules are especially useful when:
- Processing large datasets without creating unnecessary intermediate lists.
- Combining or grouping iterable data.
- Generating combinations and permutations.
- Creating reusable functions from existing functions.
- Improving performance by caching expensive function results.
- Writing decorators while preserving function metadata.

Before learning these modules, it is important to understand iterables, iterators, and lazy evaluation.

---

## 2. Iterables and Iterators

### 2.1 What is an iterable?

An **iterable** is an object that can return its elements one at a time. Examples include:

- Lists
- Tuples
- Strings
- Dictionaries
- Sets
- Files
- Generators

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

A `for` loop works with an iterable by obtaining an iterator from it.

### 2.2 What is an iterator?

An **iterator** is an object that produces values one at a time.

An iterator follows the iterator protocol:

- `__iter__()` returns the iterator itself.
- `__next__()` returns the next value.
- When no values remain, `__next__()` raises `StopIteration`.

You normally use the built-in functions `iter()` and `next()` rather than calling these special methods directly.

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30
```

Calling `next()` after the iterator is exhausted raises `StopIteration`.

```python
numbers = [10, 20]
iterator = iter(numbers)

print(next(iterator))
print(next(iterator))

# print(next(iterator))  # Raises StopIteration
```

### 2.3 Iterable vs iterator

| Iterable | Iterator |
|---|---|
| Can provide an iterator | Produces values one at a time |
| Often reusable | Usually consumed as values are requested |
| Examples: list, tuple, string | Examples: `iter(list)`, generator |
| `iter(obj)` obtains an iterator | `next(obj)` obtains the next value |

A list is iterable but is not itself an iterator:

```python
numbers = [1, 2, 3]

print(iter(numbers))
# next(numbers)  # TypeError: list is not an iterator
```

### 2.4 Lazy evaluation

Many tools in `itertools` return iterators rather than complete lists.

This is called **lazy evaluation**: values are generated when requested instead of all being calculated and stored immediately.

```python
import itertools

numbers = itertools.count(1)

print(next(numbers))
print(next(numbers))
print(next(numbers))
```

`itertools.count()` can produce an unlimited sequence. It does not build an infinite list in memory.

To materialize a finite iterator into a list:

```python
result = list(itertools.islice(itertools.count(1), 5))
print(result)  # [1, 2, 3, 4, 5]
```

Be careful when converting iterators to lists. An infinite iterator will never finish materializing.

---

## 3. The `itertools` Module

The `itertools` module provides efficient building blocks for iterator-based programming.

Its tools can be grouped into three broad categories:

1. Infinite iterators.
2. Iterators that terminate on the shortest or longest input.
3. Combinatoric iterators.

Import the module:

```python
import itertools
```

---

## 4. Infinite Iterators

Infinite iterators continue producing values until you stop requesting them.

### 4.1 `itertools.count(start=0, step=1)`

Produces an arithmetic sequence indefinitely.

**Syntax:**

```python
itertools.count(start=0, step=1)
```

- `start`: first value; defaults to `0`.
- `step`: difference between consecutive values; defaults to `1`.
- **Return value:** iterator.

```python
import itertools

counter = itertools.count(1, 2)

print(next(counter))  # 1
print(next(counter))  # 3
print(next(counter))  # 5
print(next(counter))  # 7
```

Use `count()` when you need a sequence of increasing numbers, indexes, or identifiers during iteration.

Example:

```python
for index, item in zip(itertools.count(1), ["Python", "Java", "C"]):
    print(index, item)
```

The loop terminates because `zip()` stops when the finite list is exhausted.

### 4.2 `itertools.cycle(iterable)`

Repeats the values of an iterable indefinitely.

**Syntax:**

```python
itertools.cycle(iterable)
```

- `iterable`: source iterable.
- **Return value:** iterator.

```python
import itertools

colors = itertools.cycle(["Red", "Green", "Blue"])

for _ in range(7):
    print(next(colors))
```

Output:

```text
Red
Green
Blue
Red
Green
Blue
Red
```

`cycle()` remembers the elements it has already consumed so it can repeat them. Therefore, it is not necessarily memory-free for a very large source iterable.

### 4.3 `itertools.repeat(object, times=None)`

Repeats the same object.

**Syntax:**

```python
itertools.repeat(object, times=None)
```

- `object`: value to repeat.
- `times`: number of repetitions; if omitted, repetition is infinite.
- **Return value:** iterator.

```python
import itertools

for value in itertools.repeat("Python", 3):
    print(value)
```

Output:

```text
Python
Python
Python
```

It can also be useful with `map()`:

```python
import itertools

results = map(pow, [2, 3, 4], itertools.repeat(2))
print(list(results))  # [4, 9, 16]
```

Here, `repeat(2)` supplies the exponent for each call to `pow()`.

---

## 5. Iterators That Terminate

These functions process one or more input iterables and eventually stop.

### 5.1 `itertools.chain(*iterables)`

Combines multiple iterables into one sequential iterator.

**Syntax:**

```python
itertools.chain(*iterables)
```

- `iterables`: two or more iterables.
- **Return value:** iterator.

```python
import itertools

first = [1, 2, 3]
second = [4, 5]
third = [6, 7]

combined = itertools.chain(first, second, third)

print(list(combined))
```

Output:

```text
[1, 2, 3, 4, 5, 6, 7]
```

`chain()` does not create a combined list in advance. It yields values from the first iterable, then the second, and so on.

### 5.2 `itertools.chain.from_iterable(iterable)`

Combines an iterable containing multiple iterables.

```python
import itertools

groups = [[1, 2], [3, 4], [5, 6]]

combined = itertools.chain.from_iterable(groups)

print(list(combined))
```

This is useful when the number of inner iterables is not known in advance.

### 5.3 `itertools.islice(iterable, stop)` and `islice(iterable, start, stop, step)`

Selects a portion of an iterator without requiring the complete iterator to be stored.

**Syntax:**

```python
itertools.islice(iterable, stop)
itertools.islice(iterable, start, stop, step)
```

- `iterable`: source iterable.
- `start`: starting position; defaults to `0`.
- `stop`: stopping position, excluded.
- `step`: interval between selected positions; defaults to `1`.
- **Return value:** iterator.

```python
import itertools

numbers = itertools.count(1)

first_five = itertools.islice(numbers, 5)

print(list(first_five))
```

Output:

```text
[1, 2, 3, 4, 5]
```

With start, stop, and step:

```python
values = [10, 20, 30, 40, 50, 60, 70]

result = itertools.islice(values, 1, 7, 2)

print(list(result))  # [20, 40, 60]
```

Unlike ordinary list slicing, `islice()` works with iterators and does not support negative indexes or negative steps.

### 5.4 `itertools.takewhile(predicate, iterable)`

Produces elements while the condition remains true. It stops at the first element for which the condition is false.

**Syntax:**

```python
itertools.takewhile(predicate, iterable)
```

```python
import itertools

numbers = [2, 4, 6, 8, 9, 10, 12]

result = itertools.takewhile(lambda x: x % 2 == 0, numbers)

print(list(result))
```

Output:

```text
[2, 4, 6, 8]
```

The function stops at `9`. It does not continue searching for later even numbers.

### 5.5 `itertools.dropwhile(predicate, iterable)`

Skips elements while the condition is true, then produces the remaining elements.

**Syntax:**

```python
itertools.dropwhile(predicate, iterable)
```

```python
import itertools

numbers = [2, 4, 6, 8, 9, 10, 12]

result = itertools.dropwhile(lambda x: x % 2 == 0, numbers)

print(list(result))
```

Output:

```text
[9, 10, 12]
```

After the first condition failure, all remaining values are produced, regardless of whether they satisfy the predicate.

**Difference:**

| Function | Behavior |
|---|---|
| `takewhile()` | Keeps values until the condition first becomes false |
| `dropwhile()` | Skips values until the condition first becomes false, then keeps the rest |

### 5.6 `itertools.filterfalse(predicate, iterable)`

Produces elements for which the predicate is false.

**Syntax:**

```python
itertools.filterfalse(predicate, iterable)
```

```python
import itertools

numbers = range(1, 11)

result = itertools.filterfalse(lambda x: x % 2 == 0, numbers)

print(list(result))
```

Output:

```text
[1, 3, 5, 7, 9]
```

This is similar to filtering with the opposite condition.

If `predicate` is `None`, elements that are false in a Boolean context are selected.

### 5.7 `itertools.compress(data, selectors)`

Filters data according to corresponding Boolean selector values.

**Syntax:**

```python
itertools.compress(data, selectors)
```

```python
import itertools

data = ["Python", "Java", "C", "JavaScript"]
selectors = [True, False, True, False]

result = itertools.compress(data, selectors)

print(list(result))
```

Output:

```text
['Python', 'C']
```

The result stops when either input iterable is exhausted.

### 5.8 `itertools.starmap(function, iterable)`

Calls a function using each element of the input iterable as an argument tuple.

**Syntax:**

```python
itertools.starmap(function, iterable)
```

```python
import itertools

values = [(2, 3), (3, 4), (4, 5)]

result = itertools.starmap(pow, values)

print(list(result))
```

Output:

```text
[8, 81, 1024]
```

Compare with `map()`:

```python
pairs = [(2, 3), (3, 4)]

print(list(map(lambda pair: pow(pair[0], pair[1]), pairs)))
print(list(itertools.starmap(pow, pairs)))
```

`starmap()` unpacks each tuple into separate function arguments.

### 5.9 `itertools.accumulate(iterable, func=operator.add, *, initial=None)`

Produces accumulated results.

By default, it calculates cumulative sums.

**Syntax:**

```python
itertools.accumulate(iterable, func=operator.add, *, initial=None)
```

- `iterable`: source values.
- `func`: optional binary function used to combine accumulated and next values.
- `initial`: optional starting value.
- **Return value:** iterator.

```python
import itertools

numbers = [1, 2, 3, 4, 5]

result = itertools.accumulate(numbers)

print(list(result))
```

Output:

```text
[1, 3, 6, 10, 15]
```

Using multiplication:

```python
import itertools
import operator

numbers = [1, 2, 3, 4, 5]

result = itertools.accumulate(numbers, operator.mul)

print(list(result))
```

Output:

```text
[1, 2, 6, 24, 120]
```

Using an initial value:

```python
result = itertools.accumulate([1, 2, 3], initial=10)

print(list(result))  # [10, 11, 13, 16]
```

The initial value is included as the first output.

### 5.10 `itertools.pairwise(iterable)`

Produces consecutive overlapping pairs.

**Syntax:**

```python
itertools.pairwise(iterable)
```

- **Return value:** iterator of two-element tuples.

```python
import itertools

numbers = [10, 20, 30, 40]

print(list(itertools.pairwise(numbers)))
```

Output:

```text
[(10, 20), (20, 30), (30, 40)]
```

This is useful for calculating differences between consecutive values.

```python
numbers = [10, 15, 23, 30]

differences = [
    current - previous
    for previous, current in itertools.pairwise(numbers)
]

print(differences)  # [5, 8, 7]
```

`pairwise()` was introduced in Python 3.10.

### 5.11 `itertools.zip_longest(*iterables, fillvalue=None)`

Combines iterables like `zip()`, but continues until the longest iterable is exhausted.

Missing values are replaced with `fillvalue`.

```python
import itertools

names = ["Asha", "Ravi", "Meera"]
marks = [80, 90]

result = itertools.zip_longest(names, marks, fillvalue="N/A")

print(list(result))
```

Output:

```text
[('Asha', 80), ('Ravi', 90), ('Meera', 'N/A')]
```

Compare:

- `zip()` stops at the shortest iterable.
- `zip_longest()` stops at the longest iterable.

---

## 6. Grouping with `itertools.groupby()`

### 6.1 What is groupby?

`itertools.groupby()` groups consecutive elements that have the same key value.

**Syntax:**

```python
itertools.groupby(iterable, key=None)
```

- `iterable`: source iterable.
- `key`: optional function used to calculate each item's grouping key.
- **Return value:** iterator of `(key, group_iterator)` pairs.

Example:

```python
import itertools

data = ["A", "A", "B", "B", "B", "C", "A"]

for key, group in itertools.groupby(data):
    print(key, list(group))
```

Output:

```text
A ['A', 'A']
B ['B', 'B', 'B']
C ['C']
A ['A']
```

Notice that the final `"A"` creates another group. `groupby()` groups consecutive equal keys, not all equal values throughout the iterable.

### 6.2 Sort before grouping when needed

If you want all items with the same key to be grouped together, sort the data using the same key first.

```python
import itertools

students = [
    ("Asha", "CS"),
    ("Ravi", "IT"),
    ("Meera", "CS"),
    ("Kabir", "IT"),
]

students.sort(key=lambda item: item[1])

for department, group in itertools.groupby(students, key=lambda item: item[1]):
    print(department, list(group))
```

The sorting step places equal departments next to each other.

### 6.3 Important: group iterators share the underlying source

Each group returned by `groupby()` is an iterator linked to the original source. When the outer iterator advances, earlier group iterators are no longer independently available.

If you need to retain a group, convert it to a list while processing it:

```python
for key, group in itertools.groupby(data):
    saved_group = list(group)
    print(key, saved_group)
```

---

## 7. Combinatoric Iterators

Combinatoric tools generate arrangements and selections from input values.

They are useful in:
- Generating test cases.
- Exploring possible arrangements.
- Probability problems.
- Scheduling and assignment problems.
- Search and optimization tasks.

### 7.1 `itertools.product()`

Calculates the Cartesian product of input iterables.

**Syntax:**

```python
itertools.product(*iterables, repeat=1)
```

- `iterables`: input iterables.
- `repeat`: number of repetitions of the input iterable collection.
- **Return value:** iterator of tuples.

```python
import itertools

colors = ["Red", "Blue"]
sizes = ["S", "M"]

result = itertools.product(colors, sizes)

print(list(result))
```

Output:

```text
[
    ('Red', 'S'),
    ('Red', 'M'),
    ('Blue', 'S'),
    ('Blue', 'M')
]
```

Using `repeat`:

```python
result = itertools.product([0, 1], repeat=3)

print(list(result))
```

This generates all three-position combinations of `0` and `1`.

If the input iterable lengths are \(n_1, n_2, \ldots, n_k\), the output contains:

\[
n_1 \times n_2 \times \cdots \times n_k
\]

tuples.

### 7.2 `itertools.permutations(iterable, r=None)`

Generates ordered arrangements of elements.

**Syntax:**

```python
itertools.permutations(iterable, r=None)
```

- `iterable`: source values.
- `r`: length of each permutation; defaults to the length of the input.
- **Return value:** iterator of tuples.

```python
import itertools

items = ["A", "B", "C"]

result = itertools.permutations(items, 2)

print(list(result))
```

Output:

```text
[
    ('A', 'B'),
    ('A', 'C'),
    ('B', 'A'),
    ('B', 'C'),
    ('C', 'A'),
    ('C', 'B')
]
```

Order matters: `('A', 'B')` and `('B', 'A')` are different permutations.

For `n` distinct input positions and a permutation length `r`, the number of results is:

\[
P(n,r) = \frac{n!}{(n-r)!}
\]

### 7.3 `itertools.combinations(iterable, r)`

Generates selections of `r` elements where order does not matter.

```python
import itertools

items = ["A", "B", "C"]

result = itertools.combinations(items, 2)

print(list(result))
```

Output:

```text
[('A', 'B'), ('A', 'C'), ('B', 'C')]
```

`('A', 'B')` and `('B', 'A')` are treated as the same selection, so only one appears.

The number of combinations for `n` distinct input positions and selection size `r` is:

\[
C(n,r) = \frac{n!}{r!(n-r)!}
\]

### 7.4 `itertools.combinations_with_replacement(iterable, r)`

Generates combinations in which the same input position may be selected more than once.

```python
import itertools

items = ["A", "B", "C"]

result = itertools.combinations_with_replacement(items, 2)

print(list(result))
```

Output:

```text
[
    ('A', 'A'),
    ('A', 'B'),
    ('A', 'C'),
    ('B', 'B'),
    ('B', 'C'),
    ('C', 'C')
]
```

### 7.5 Comparing product, permutations, and combinations

| Function | Order matters? | Repetition of input positions? |
|---|---|---|
| `product()` | Position/order is represented in each tuple | Depends on the input positions and `repeat` |
| `permutations()` | Yes | No |
| `combinations()` | No | No |
| `combinations_with_replacement()` | No | Yes |

Example using `A`, `B`, and `C`, selecting two values:

- Product: includes pairs such as `('A', 'A')` when the same iterable is supplied twice.
- Permutations: includes `('A', 'B')` and `('B', 'A')`.
- Combinations: includes only `('A', 'B')`.
- Combinations with replacement: includes `('A', 'A')`, but not a separate `('A', 'A')` from another ordering.

### 7.6 Combinatoric iterators use positions

If the input contains repeated values, combinatoric iterators treat separate positions as distinct.

```python
import itertools

items = ["A", "A", "B"]

print(list(itertools.permutations(items, 2)))
```

Some resulting tuples may look identical because the input contains duplicate values, even though they came from different input positions.

If you need unique value-level results, consider removing duplicates before generating combinations or permutations.

---

## 8. The `functools` Module

The `functools` module provides higher-order function tools. A higher-order function is a function that accepts another function as an argument, returns a function, or both.

Import it:

```python
import functools
```

Important tools include:

- `reduce()`
- `partial()`
- `lru_cache()`
- `cache()`
- `wraps()`
- `singledispatch()`
- `total_ordering()`
- `cmp_to_key()`
- `cached_property()`

---

## 9. `functools.reduce()`

### 9.1 What is reduce?

`reduce()` repeatedly applies a function to the items of an iterable, combining them into a single result.

**Syntax:**

```python
functools.reduce(function, iterable, initial=...)
```

- `function`: a function accepting two arguments.
- `iterable`: source values.
- `initial`: optional starting value.
- **Return value:** accumulated result.

Example:

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, numbers)

print(result)  # 15
```

Conceptually:

```text
1 + 2 = 3
3 + 3 = 6
6 + 4 = 10
10 + 5 = 15
```

### 9.2 Using an initial value

```python
from functools import reduce

numbers = [1, 2, 3]

result = reduce(lambda a, b: a + b, numbers, 10)

print(result)  # 16
```

The initial value becomes the starting accumulator.

When an initial value is supplied, it is returned if the iterable is empty. Without an initial value, reducing an empty iterable raises `TypeError`.

### 9.3 Product using reduce

```python
from functools import reduce
from operator import mul

numbers = [2, 3, 4]

product = reduce(mul, numbers)

print(product)  # 24
```

### 9.4 When should you use reduce?

Use `reduce()` when an iterable must be combined into one result using a two-argument operation.

However, prefer clearer built-ins when available:

```python
numbers = [1, 2, 3, 4]

print(sum(numbers))
```

For multiplication, `math.prod()` is often clearer than `reduce(mul, ...)`.

---

## 10. `functools.partial()`

### 10.1 What is partial?

`partial()` creates a new callable by fixing some positional or keyword arguments of an existing function.

This is called **partial function application**.

**Syntax:**

```python
functools.partial(function, /, *args, **keywords)
```

- `function`: original callable.
- `args`: positional arguments to pre-fill.
- `keywords`: keyword arguments to pre-fill.
- **Return value:** a new partial object that can be called like a function.

### 10.2 Basic example

```python
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print(square(5))  # 25
print(cube(3))    # 27
```

The exponent is fixed, while the base is supplied when calling the new function.

### 10.3 Fixing positional arguments

```python
from functools import partial

def greet(greeting, name):
    return f"{greeting}, {name}!"

say_hello = partial(greet, "Hello")

print(say_hello("Asha"))
print(say_hello("Ravi"))
```

### 10.4 Practical use with sorting

```python
from functools import partial

def round_price(price, digits):
    return round(price, digits)

round_two = partial(round_price, digits=2)

print(round_two(15.6789))
```

`partial()` is useful when the same function is repeatedly called with some fixed configuration.

---

## 11. Function Caching

Caching stores the result of a function call so that a repeated call with the same arguments can reuse the earlier result.

This is useful when:
- A function performs an expensive calculation.
- The same inputs occur repeatedly.
- The result depends only on the function's arguments and relevant stable state.

### 11.1 `functools.lru_cache()`

`lru_cache()` adds memoization to a function using a least-recently-used cache policy.

**Syntax:**

```python
functools.lru_cache(maxsize=128, typed=False)
```

- `maxsize`: maximum number of cached calls; defaults to `128`. Use `None` for an unbounded cache.
- `typed`: if `True`, arguments of different types are cached separately.
- **Return value:** decorator that wraps a function.

Example:

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def square(number):
    print("Calculating...")
    return number * number

print(square(5))
print(square(5))
print(square(6))
```

The second call to `square(5)` can reuse the cached result and does not execute the function body again.

### 11.2 Fibonacci without caching

```python
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)
```

This recursive implementation repeats many calculations.

### 11.3 Fibonacci with `lru_cache`

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(35))
```

Previously calculated Fibonacci values are reused.

### 11.4 Cache information

A function decorated with `lru_cache()` provides useful cache-management methods:

- `cache_info()`: returns cache statistics.
- `cache_clear()`: clears the cache.
- `cache_parameters()`: returns configured cache parameters.

```python
print(fibonacci.cache_info())
fibonacci.cache_clear()
print(fibonacci.cache_info())
```

Cache information includes hits, misses, maximum size, and current size.

### 11.5 Important limitations of lru_cache

1. Function arguments must be hashable because they are used as cache keys.
2. The function should ideally return the same result for the same arguments.
3. Caching a function that depends on changing external state can return stale results.
4. Cached values remain in memory until evicted or cleared.
5. Caching is not automatically beneficial for every function.

Avoid using it indiscriminately on functions that read files, query changing databases, depend on current time, or perform side effects.

### 11.6 `functools.cache()`

`cache()` is an unbounded caching decorator. It is equivalent to `lru_cache(maxsize=None)`.

```python
from functools import cache

@cache
def factorial_like(n):
    if n <= 1:
        return 1
    return n * factorial_like(n - 1)

print(factorial_like(10))
```

Use `cache()` when an unbounded cache is appropriate. Remember that it can continue growing as new argument combinations are used.

`cache()` was introduced in Python 3.9.

---

## 12. Writing Decorators with `functools.wraps()`

### 12.1 What is a decorator?

A decorator is a callable that takes a function and returns a replacement or wrapped function.

Decorators are commonly used for:
- Logging.
- Timing.
- Authentication and authorization checks.
- Validation.
- Caching.
- Access control.

Example of a simple decorator:

```python
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper

@my_decorator
def greet():
    print("Hello!")

greet()
```

### 12.2 The metadata problem

A wrapper function can hide information about the original function.

```python
def my_decorator(func):
    def wrapper():
        return func()

    return wrapper

def greet():
    """Display a greeting."""
    print("Hello!")

wrapped = my_decorator(greet)

print(wrapped.__name__)
print(wrapped.__doc__)
```

The wrapper's name and documentation are returned instead of the original function's metadata.

### 12.3 `functools.wraps()`

`wraps()` is a decorator helper that preserves important metadata from the original function.

```python
from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper():
        return func()

    return wrapper

@my_decorator
def greet():
    """Display a greeting."""
    print("Hello!")

print(greet.__name__)
print(greet.__doc__)
```

The decorated function retains the original function's name and documentation.

### 12.4 A decorator that accepts arguments

A reusable decorator should normally support arbitrary positional and keyword arguments.

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Calling:", func.__name__)
        result = func(*args, **kwargs)
        print("Finished:", func.__name__)
        return result

    return wrapper

@log_call
def add(a, b):
    return a + b

print(add(10, 20))
```

`*args` and `**kwargs` allow the wrapper to forward the original function's arguments.

### 12.5 Decorator execution order

```python
@decorator
def my_function():
    pass
```

This is equivalent to:

```python
def my_function():
    pass

my_function = decorator(my_function)
```

Decorators are applied when the function definition is executed, not each time the function is called.

---

## 13. `functools.singledispatch()`

### 13.1 What is singledispatch?

`singledispatch()` creates a generic function that selects an implementation based on the type of its first argument.

This is useful when one operation needs different behavior for different input types.

```python
from functools import singledispatch

@singledispatch
def describe(value):
    return f"General value: {value}"

@describe.register
def _(value: int):
    return f"Integer: {value}"

@describe.register
def _(value: list):
    return f"List with {len(value)} elements"

print(describe(10))
print(describe([1, 2, 3]))
print(describe("Python"))
```

The most specific registered implementation is selected for the first argument's type.

### 13.2 Registering implementations

You can register functions using the decorator form:

```python
@describe.register
def _(value: str):
    return f"Text: {value}"
```

Or provide the type explicitly:

```python
@describe.register(float)
def _(value):
    return f"Floating-point number: {value}"
```

### 13.3 Registering multiple types

A function can be registered for multiple types using a union annotation in supported Python versions, or by registering each type separately.

```python
from functools import singledispatch

@singledispatch
def process(value):
    return "Other type"

@process.register(int)
@process.register(float)
def _(value):
    return value * 2
```

`singledispatch()` dispatches on one argument: the first argument after binding. It is not general multiple-dispatch across all argument types.

---

## 14. `functools.total_ordering()`

### 14.1 What is total_ordering?

`total_ordering` is a class decorator that helps create the remaining comparison methods when a class defines equality and one ordering operation.

Python comparison methods include:

- `__eq__()` — equal.
- `__lt__()` — less than.
- `__le__()` — less than or equal.
- `__gt__()` — greater than.
- `__ge__()` — greater than or equal.

Implementing every method manually can be repetitive.

### 14.2 Example

```python
from functools import total_ordering

@total_ordering
class Student:
    def __init__(self, marks):
        self.marks = marks

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.marks == other.marks

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.marks < other.marks

first = Student(75)
second = Student(90)

print(first < second)
print(first <= second)
print(first > second)
print(first >= second)
```

`total_ordering` fills in the other ordering methods based on the implemented methods.

It does not remove the need to define meaningful equality and ordering behavior. The generated methods may also be slower than implementing all comparison methods directly.

---

## 15. `functools.cmp_to_key()`

### 15.1 What is cmp_to_key?

`cmp_to_key()` converts an older-style comparison function into a key function that can be used by sorting operations.

A comparison function traditionally returns:

- A negative number if the first value should come before the second.
- Zero if they are equivalent for sorting.
- A positive number if the first value should come after the second.

Modern Python sorting normally uses a `key` function instead.

### 15.2 Example

```python
from functools import cmp_to_key

def compare_length(a, b):
    if len(a) < len(b):
        return -1
    if len(a) > len(b):
        return 1
    return 0

words = ["python", "is", "powerful", "and", "easy"]

sorted_words = sorted(words, key=cmp_to_key(compare_length))

print(sorted_words)
```

For ordinary sorting, prefer a direct key function:

```python
words = ["python", "is", "powerful", "and", "easy"]

print(sorted(words, key=len))
```

Use `cmp_to_key()` when integrating an existing comparison function or implementing a sorting rule that is naturally expressed as pairwise comparison.

---

## 16. `functools.cached_property()`

### 16.1 What is cached_property?

`cached_property` turns a method into a property whose result is calculated once and then stored on the instance.

It is useful when:
- A property calculation is expensive.
- The result is used repeatedly.
- The underlying instance data does not change after the value is calculated, or you manage invalidation carefully.

```python
from functools import cached_property

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @cached_property
    def area(self):
        print("Calculating area...")
        return self.width * self.height

rectangle = Rectangle(10, 5)

print(rectangle.area)
print(rectangle.area)
```

The calculation is performed on first access. Later access uses the stored value.

### 16.2 Clearing a cached property

The cached value can be removed from the instance's attribute dictionary:

```python
del rectangle.area
```

The next access calculates the property again.

Be careful: if the width or height changes after `area` has been cached, the stored result will not automatically update. Delete the cached attribute when recalculation is required.

`cached_property` typically requires instances with a writable `__dict__`; it does not work with every class layout, such as many `__slots__`-only classes.

---

## 17. Choosing the Right Tool

| Requirement | Useful tool | Reason |
|---|---|---|
| Generate a sequence | `itertools.count()` | Lazy infinite counter |
| Repeat values | `cycle()` or `repeat()` | Reusable iterator patterns |
| Combine iterables | `chain()` | Sequential iteration |
| Read part of an iterator | `islice()` | Lazy slicing |
| Stop or skip based on a condition | `takewhile()` / `dropwhile()` | Conditional iterator processing |
| Filter false values | `filterfalse()` | Inverse filtering |
| Select by Boolean flags | `compress()` | Selector-based filtering |
| Apply function to argument tuples | `starmap()` | Argument unpacking |
| Cumulative operations | `accumulate()` | Running totals or products |
| Consecutive pairs | `pairwise()` | Neighbor comparisons |
| Group consecutive keys | `groupby()` | Grouped iteration |
| Generate arrangements | `permutations()` | Ordered selections |
| Generate selections | `combinations()` | Unordered selections |
| Generate repeated selections | `combinations_with_replacement()` | Unordered selections with repetition |
| Combine every possibility | `product()` | Cartesian product |
| Reduce to one value | `reduce()` | Repeated binary operation |
| Fix function arguments | `partial()` | Reusable configured callable |
| Cache function results | `lru_cache()` / `cache()` | Avoid repeated computation |
| Preserve decorator metadata | `wraps()` | Keep original function metadata |
| Dispatch by first argument type | `singledispatch()` | Type-specific implementation |
| Generate comparison methods | `total_ordering()` | Reduce comparison boilerplate |
| Adapt comparison function | `cmp_to_key()` | Compatibility with key-based sorting |
| Cache an instance property | `cached_property()` | Calculate property once per instance |

---

## 18. Common Mistakes

### Mistake 1: Trying to reuse an exhausted iterator

Iterators are generally consumed as values are requested.

```python
numbers = iter([1, 2, 3])

print(list(numbers))
print(list(numbers))  # Empty list
```

Create a new iterator if you need to iterate again, or store the values in a reusable collection when appropriate.

### Mistake 2: Converting an infinite iterator directly into a list

```python
numbers = itertools.count(1)

# list(numbers)  # Never finishes
```

Use `islice()` or another stopping condition to limit the number of requested values.

### Mistake 3: Thinking `takewhile()` filters every matching value

`takewhile()` stops at the first false condition. It does not resume later.

Use `filter()` or `filterfalse()` when you need to examine all elements.

### Mistake 4: Thinking `groupby()` groups all matching values automatically

`groupby()` groups consecutive equal keys. Sort by the same key first if all matching values must be in one group.

### Mistake 5: Forgetting that groupby group iterators are shared

Convert each group to a list while processing it if you need to retain its values.

### Mistake 6: Confusing combinations and permutations

- Permutations: order matters.
- Combinations: order does not matter.

Choose the correct operation for the problem.

### Mistake 7: Generating too many combinations

The number of results can grow very quickly. For large inputs, generating all permutations or combinations can consume substantial time and memory if materialized.

Iterate lazily and reduce the search space where possible.

### Mistake 8: Using reduce when a built-in is clearer

Use `sum()` for addition and `math.prod()` for multiplication when appropriate. Readability matters.

### Mistake 9: Caching functions with changing external state

A cached function may return an old result if its output depends on changing files, databases, time, or global state.

Cache only when the result is stable for the cache key, or explicitly manage invalidation.

### Mistake 10: Caching unhashable arguments

`lru_cache()` and `cache()` need hashable arguments.

Lists and dictionaries cannot normally be used directly as cache keys.

### Mistake 11: Forgetting `wraps()` in custom decorators

Without `@wraps(func)`, the wrapper can hide the original function's name, documentation, and other metadata.

### Mistake 12: Assuming singledispatch checks every argument

`singledispatch()` selects an implementation based on the first argument's type only.

### Mistake 13: Assuming cached_property updates automatically

A cached property does not automatically recalculate when its source attributes change. Invalidate it when necessary.

---

## 19. Best Practices

1. Prefer iterator-based processing when you do not need all results stored at once.
2. Use `islice()` to limit infinite or very large iterators.
3. Use `chain()` instead of repeatedly creating intermediate combined lists.
4. Use `groupby()` only after considering whether the data needs sorting.
5. Convert group iterators to lists immediately if their values must be retained.
6. Estimate the number of results before generating large combinations or permutations.
7. Prefer `sum()`, `math.prod()`, and other clear built-ins over unnecessary `reduce()` calls.
8. Use `partial()` when it makes repeated function calls simpler and clearer.
9. Cache only functions whose results are stable for their arguments.
10. Choose a sensible cache size when using `lru_cache()`.
11. Use `wraps()` in custom decorators.
12. Keep decorators transparent by forwarding `*args`, `**kwargs`, and the wrapped function's return value.
13. Use `singledispatch()` when type-specific behavior belongs behind one common interface.
14. Use `cached_property()` only when the calculated value can safely remain cached until invalidated.
15. Test edge cases such as empty iterables, one-element iterables, duplicate values, and exhausted iterators.

---

## 20. Practical Examples

### 20.1 Flatten a nested list using chain

```python
import itertools

nested = [
    [1, 2, 3],
    [4, 5],
    [6, 7, 8],
]

flattened = list(itertools.chain.from_iterable(nested))

print(flattened)
```

### 20.2 Generate all product configurations

```python
import itertools

colors = ["Black", "White"]
sizes = ["S", "M", "L"]
materials = ["Cotton", "Polyester"]

configurations = itertools.product(colors, sizes, materials)

for configuration in configurations:
    print(configuration)
```

### 20.3 Calculate running account balances

```python
import itertools
import operator

transactions = [1000, -200, -150, 500, -100]

balances = itertools.accumulate(transactions, operator.add)

for balance in balances:
    print(balance)
```

Each output represents the balance after applying the next transaction, assuming the starting balance is zero.

### 20.4 Compare consecutive measurements

```python
import itertools

temperatures = [25, 27, 26, 30, 29]

for previous, current in itertools.pairwise(temperatures):
    print("Change:", current - previous)
```

### 20.5 Generate teams

```python
import itertools

students = ["Asha", "Ravi", "Meera", "Kabir"]

teams = itertools.combinations(students, 2)

for team in teams:
    print(team)
```

### 20.6 Cache an expensive calculation

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def calculate_square(number):
    print("Performing calculation...")
    return number ** 2

print(calculate_square(12))
print(calculate_square(12))
print(calculate_square(15))

print(calculate_square.cache_info())
```

### 20.7 Create configured functions with partial

```python
from functools import partial

def calculate_discount(price, percentage):
    return price - (price * percentage / 100)

student_discount = partial(calculate_discount, percentage=10)
festival_discount = partial(calculate_discount, percentage=25)

print(student_discount(1000))
print(festival_discount(1000))
```

### 20.8 Create a logging decorator

```python
from functools import wraps

def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Starting {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result

    return wrapper

@log_execution
def multiply(a, b):
    return a * b

print(multiply(5, 4))
```

---

## 21. Practical Tasks for Day 24

Complete these tasks in your `practice.py` file. Try to implement each program yourself before looking up a solution.

### Task 1: Infinite Sequence Explorer

Create a program that:

- Uses `itertools.count()` to generate numbers.
- Accepts a starting value and step.
- Displays a specified number of values.
- Uses `islice()` to limit the output.

Concepts: `count()`, `islice()`, iterators.

### Task 2: Circular Turn Manager

Create a program that:

- Stores a list of player names.
- Uses `cycle()` to repeat player turns.
- Displays a specified number of turns.
- Handles an empty player list.

Concepts: `cycle()`, `islice()`, iteration.

### Task 3: Nested List Flattener

Create a program that:

- Accepts a list containing multiple lists.
- Combines all inner lists into one iterator.
- Displays the flattened result.
- Explains why `chain.from_iterable()` is useful.

Concepts: `chain()`, `chain.from_iterable()`.

### Task 4: Conditional Iterator Processor

Create a program that:

- Accepts a sequence of numbers.
- Uses `takewhile()` to display values until a condition fails.
- Uses `dropwhile()` to display the remaining values.
- Uses `filterfalse()` to select values that do not satisfy a condition.

Concepts: `takewhile()`, `dropwhile()`, `filterfalse()`.

### Task 5: Running Account Balance

Create a program that:

- Accepts a starting balance and a sequence of transactions.
- Uses `accumulate()` to calculate the running balance.
- Displays the balance after every transaction.
- Handles deposits and withdrawals.

Concepts: `accumulate()`, `operator.add`.

### Task 6: Student Grouping with groupby

Create a program that:

- Stores student names and departments.
- Sorts students by department.
- Uses `groupby()` to group students.
- Displays department-wise student lists.

Concepts: `groupby()`, `sorted()`, key functions.

### Task 7: Product Configuration Generator

Create a program that:

- Stores possible colors, sizes, and materials.
- Uses `product()` to generate every configuration.
- Displays the configurations.
- Displays the total number of possible configurations.

Concepts: `product()`, Cartesian product, counting combinations.

### Task 8: Team and Match Generator

Create a program that:

- Accepts a list of players.
- Uses `combinations()` to generate possible two-player teams.
- Uses `permutations()` to generate ordered player arrangements.
- Explains the difference between the two result sets.

Concepts: `combinations()`, `permutations()`.

### Task 9: Cached Fibonacci Calculator

Create a program that:

- Implements recursive Fibonacci calculation.
- Decorates the function with `lru_cache()`.
- Calculates a large Fibonacci value.
- Displays cache statistics.
- Clears the cache and checks the statistics again.

Concepts: `lru_cache()`, `cache_info()`, `cache_clear()`.

### Task 10: Function Utility Toolkit

Create a small program that demonstrates:

- `partial()` to create a configured function.
- `wraps()` to build a metadata-preserving decorator.
- `singledispatch()` to process different data types.
- `reduce()` to combine a sequence of values.

Concepts: `functools` utilities, higher-order functions, decorators.

---

## 22. Independent Practice Questions

These questions are for additional practice. Implement them independently in `practice.py` or in separate files inside the Day 24 folder.

### Beginner

1. Create an iterator from a list and retrieve values using `next()`.
2. Demonstrate what happens when an iterator is exhausted.
3. Use `itertools.count()` to generate the first ten integers.
4. Use `itertools.count()` with a custom starting value and step.
5. Use `itertools.cycle()` to repeat three colors.
6. Use `itertools.repeat()` to repeat a message five times.
7. Combine three lists using `chain()`.
8. Flatten a nested list using `chain.from_iterable()`.
9. Extract the first five values from `count()` using `islice()`.
10. Use `takewhile()` to retrieve values until a condition fails.
11. Use `dropwhile()` to skip initial values matching a condition.
12. Use `filterfalse()` to select odd numbers.
13. Use `compress()` to select values using Boolean selectors.
14. Use `starmap()` to calculate powers from pairs of values.
15. Use `accumulate()` to calculate cumulative sums.

### Intermediate

16. Use `accumulate()` with multiplication to calculate cumulative products.
17. Use `accumulate()` with a custom function to calculate running maximum values.
18. Use `pairwise()` to calculate differences between consecutive measurements.
19. Use `zip_longest()` to combine lists of unequal lengths.
20. Group consecutive equal values using `groupby()`.
21. Sort records by category before grouping them with `groupby()`.
22. Generate all pairs from a list using `combinations()`.
23. Generate all ordered pairs using `permutations()`.
24. Generate combinations with repeated selections.
25. Generate a Cartesian product of three option lists.
26. Calculate how many results a Cartesian product will produce before generating it.
27. Use `reduce()` to calculate the product of a list.
28. Use `reduce()` with an initial value.
29. Use `partial()` to create a function with a fixed argument.
30. Use `lru_cache()` to optimize a recursive Fibonacci function.

### Advanced

31. Build a lazy data-processing pipeline using `map()`, `filter()`, and `itertools`.
32. Process a large iterator in fixed-size batches using `islice()`.
33. Use `groupby()` to calculate totals for consecutive categories in sorted transaction data.
34. Generate possible schedules using `product()` and filter invalid schedules.
35. Compare the number of results from permutations and combinations for different values of `n` and `r`.
36. Create a decorator using `wraps()` that measures and prints function execution time.
37. Create a decorator that accepts its own configuration arguments.
38. Use `singledispatch()` to process integers, strings, lists, and dictionaries differently.
39. Use `total_ordering()` to define comparison behavior for a custom class.
40. Use `cached_property()` for an expensive object property and demonstrate invalidation.
41. Use `cmp_to_key()` to sort strings using a custom comparison function.
42. Compare an ordinary recursive function with an `lru_cache()` version.
43. Inspect cache hits and misses using `cache_info()`.
44. Demonstrate why caching a function that depends on changing external state can produce stale results.
45. Build a small utility module that combines iterator processing and reusable function decorators.

---

## 23. Interview and Revision Questions

1. What is an iterable?
2. What is an iterator?
3. What is the iterator protocol?
4. What do `iter()` and `next()` do?
5. What is lazy evaluation?
6. Why are iterators useful for large datasets?
7. What is the purpose of the `itertools` module?
8. What does `itertools.count()` generate?
9. What is the difference between `cycle()` and `repeat()`?
10. What does `chain()` do?
11. What is the difference between `chain()` and `chain.from_iterable()`?
12. What is the purpose of `islice()`?
13. What is the difference between `takewhile()` and `dropwhile()`?
14. What does `filterfalse()` do?
15. How does `compress()` work?
16. What is the purpose of `starmap()`?
17. What does `accumulate()` return?
18. What is the difference between `accumulate()` and `reduce()`?
19. What does `pairwise()` generate?
20. What is the difference between `zip()` and `zip_longest()`?
21. How does `groupby()` work?
22. Does `groupby()` automatically group all equal values across an unsorted iterable?
23. Why should data sometimes be sorted before using `groupby()`?
24. What is a Cartesian product?
25. What is the difference between product and permutations?
26. What is the difference between combinations and permutations?
27. What does combinations with replacement mean?
28. Why can generating permutations become expensive?
29. What is a higher-order function?
30. What does `functools.reduce()` do?
31. When should `sum()` be preferred over `reduce()`?
32. What is partial function application?
33. What does `functools.partial()` return?
34. What is memoization?
35. What is the purpose of `lru_cache()`?
36. What is the difference between `cache()` and `lru_cache()`?
37. Why must cached function arguments be hashable?
38. What do `cache_info()` and `cache_clear()` do?
39. What is a decorator?
40. Why should `functools.wraps()` be used in decorators?
41. What is `singledispatch()`?
42. Which argument does `singledispatch()` use to select an implementation?
43. What does `total_ordering()` do?
44. What is the purpose of `cmp_to_key()`?
45. What is `cached_property()` and when should it be invalidated?

---

## 24. Quick Summary

- An iterable can provide an iterator; an iterator produces values one at a time.
- Iterators are commonly consumed as values are requested.
- Lazy evaluation avoids creating all results in memory immediately.
- `count()`, `cycle()`, and `repeat()` create useful repeating or infinite iterators.
- `chain()` combines iterables; `islice()` selects a limited portion of an iterator.
- `takewhile()`, `dropwhile()`, `filterfalse()`, and `compress()` provide iterator filtering patterns.
- `starmap()` calls functions using unpacked argument tuples.
- `accumulate()` produces running results, while `pairwise()` produces consecutive pairs.
- `groupby()` groups consecutive equal keys; sort first when all matching values must be together.
- `product()`, `permutations()`, and `combinations()` generate different kinds of selections and arrangements.
- `reduce()` combines an iterable into one result.
- `partial()` creates a callable with some arguments already supplied.
- `lru_cache()` and `cache()` reuse results for repeated function calls.
- `wraps()` preserves metadata when writing decorators.
- `singledispatch()` selects an implementation based on the first argument's type.
- `total_ordering()` helps generate comparison methods.
- `cmp_to_key()` adapts comparison functions for key-based sorting.
- `cached_property()` stores a calculated property value on an instance.

**Most important concepts:** Understand lazy iteration, `chain()`, `islice()`, `accumulate()`, `groupby()`, combinations versus permutations, `partial()`, caching, and writing decorators with `wraps()`.
