# Day 05 --- Loops

## 1. Learning Objectives

By the end of this lesson, you should be able to: - Explain why loops
are used. - Use `for` and `while` loops. - Understand `range()` and its
arguments. - Control loops using `break`, `continue`, and `pass`. -
Write nested loops and use loop `else`. - Build multiplication tables,
factorials, prime checkers, and patterns.

## 2. Introduction: What Is a Loop?

A loop repeats a block of code. Instead of writing the same statement
many times, you can write it once and let a loop repeat it.

Without a loop:

``` python
print(1)
print(2)
print(3)
print(4)
print(5)
```

With a loop:

``` python
for number in range(1, 6):
    print(number)
```

Python has two main loop statements: - `for`: iterates over the items of
an iterable. - `while`: repeats while a condition remains true.

## 3. The `for` Loop

A `for` loop gets items from an iterable one at a time and executes its
body once for each item.

An **iterable** is an object that can provide its elements one at a
time. Common examples are strings, lists, tuples, dictionaries, sets,
ranges, and files.

### Syntax

``` python
for variable in iterable:
    # statements executed for each item
```

The loop variable receives the next item on each iteration. The loop
ends when the iterable has no more items.

### Iterating over a string

``` python
for character in "Python":
    print(character)
```

Output:

``` text
P
y
t
h
o
n
```

### Iterating over a list

``` python
languages = ["Python", "Java", "C++"]

for language in languages:
    print(language)
```

### Calculating a total

``` python
numbers = [10, 20, 30, 40]
total = 0

for number in numbers:
    total += number

print("Total:", total)
```

The variable `total` is an **accumulator**: it stores a running result
as the loop progresses.

### Iterating over a dictionary

Iterating over a dictionary directly produces its keys:

``` python
student = {"name": "Asha", "age": 21}

for key in student:
    print(key)
```

To iterate over keys and values together, use `.items()`:

``` python
for key, value in student.items():
    print(key, value)
```

Dictionary methods are covered in more detail on Day 09.

## 4. The `range()` Function

The built-in `range()` function represents an immutable sequence of
integers. It is commonly used when a loop needs to repeat a specific
number of times.

### Form 1: `range(stop)`

``` python
range(stop)
```

Generates integers from `0` up to, but not including, `stop`.

``` python
for number in range(5):
    print(number)
```

Output: `0 1 2 3 4`

### Form 2: `range(start, stop)`

``` python
range(start, stop)
```

Generates integers from `start` up to, but not including, `stop`.

``` python
for number in range(1, 6):
    print(number)
```

Output: `1 2 3 4 5`

### Form 3: `range(start, stop, step)`

``` python
range(start, stop, step)
```

Generates integers beginning at `start`, moving by `step`, and stopping
before reaching or passing the stop boundary.

``` python
for number in range(2, 11, 2):
    print(number)
```

Output: `2 4 6 8 10`

### Arguments

  Argument   Meaning
  ---------- -------------------------------------------------------
  `start`    Starting integer; defaults to `0` when omitted
  `stop`     Required boundary; excluded from the sequence
  `step`     Difference between successive values; defaults to `1`

Important rules: - `stop` is excluded. - `step` cannot be zero; zero
raises `ValueError`. - A positive step moves upward. - A negative step
moves downward. - The arguments must be integers (or objects
implementing the integer index protocol).

### Counting backwards

``` python
for number in range(5, 0, -1):
    print(number)
```

Output: `5 4 3 2 1`

### Converting a range to a list

``` python
numbers = list(range(1, 6))
print(numbers)  # [1, 2, 3, 4, 5]
```

A `range` object represents a sequence; it does not create a list
containing every number. It is memory-efficient for large ranges. It
supports iteration, indexing, membership testing, and `len()`.

``` python
values = range(2, 10, 2)

print(values[1])   # 4
print(6 in values) # True
print(len(values)) # 4
```

## 5. The `while` Loop

A `while` loop repeatedly executes its body as long as its condition
evaluates to `True`.

Use it when repetition depends on a condition and the number of
iterations may not be known in advance.

### Syntax

``` python
while condition:
    # statements executed while condition is True
```

Python checks the condition before every iteration.

### Example: Print 1 to 5

``` python
number = 1

while number <= 5:
    print(number)
    number += 1
```

Execution: 1. `number` starts at 1. 2. Python checks `number <= 5`. 3.
If true, it prints the number. 4. It increments the number. 5. It checks
the condition again. 6. When `number` becomes 6, the condition is false
and the loop ends.

### Avoiding infinite loops

Incorrect:

``` python
number = 1

while number <= 5:
    print(number)
```

The value never changes, so the condition remains true forever. Update
the loop-control variable or otherwise ensure the condition can
eventually become false.

### User-controlled repetition

``` python
password = ""

while password != "python123":
    password = input("Enter password: ")

print("Access granted.")
```

This simple example has no attempt limit and is not a secure
authentication system.

### Sentinel-controlled input

A **sentinel value** is a special input that signals the loop to stop.

``` python
total = 0
number = int(input("Enter a number (0 to stop): "))

while number != 0:
    total += number
    number = int(input("Enter a number (0 to stop): "))

print("Total:", total)
```

The sentinel `0` is not added to the total.

## 6. Choosing Between `for` and `while`

  -----------------------------------------------------------------------
  `for` loop                          `while` loop
  ----------------------------------- -----------------------------------
  Iterates over an iterable           Repeats while a condition is true

  Useful for processing a sequence    Useful when repetition depends on a
                                      condition

  Common with `range()` for a known   Common when the number of
  count                               iterations is unknown

  Advances to the next item           Programmer usually updates the
  automatically                       condition-related state
  -----------------------------------------------------------------------

Use `for` to process every item in a list, iterate over a string, or
repeat a known number of times. Use `while` to continue until a user
enters a sentinel value or until a condition changes.

Both can solve many of the same problems. Choose the one that makes the
intention clearer.

## 7. Loop-Control Statements

Python provides `break`, `continue`, and `pass` to affect normal loop
execution.

### 7.1 `break`

`break` immediately terminates the nearest enclosing loop. Execution
continues at the first statement after that loop.

``` python
for number in range(1, 10):
    if number == 5:
        break
    print(number)
```

Output:

``` text
1
2
3
4
```

Example: stop searching after finding a target.

``` python
numbers = [10, 20, 30, 40, 50]
target = 30

for number in numbers:
    if number == target:
        print("Value found.")
        break
```

### 7.2 `continue`

`continue` skips the remaining statements in the current iteration and
moves to the next iteration of the nearest enclosing loop.

``` python
for number in range(1, 11):
    if number % 2 == 0:
        continue
    print(number)
```

Output: `1 3 5 7 9`

The `print()` statement is skipped for even numbers.

### 7.3 `pass`

`pass` is a null operation. It does nothing and execution proceeds
normally.

``` python
for number in range(5):
    if number == 2:
        pass
    print(number)
```

Output: `0 1 2 3 4`

It is useful as a placeholder when Python syntax requires a statement
but the block has not been implemented yet.

### Comparison

  Statement    Behavior
  ------------ --------------------------------------------
  `break`      Exits the nearest enclosing loop
  `continue`   Skips the rest of the current iteration
  `pass`       Does nothing; execution continues normally

Remember: `pass` does not skip an iteration. `continue` does.

## 8. Nested Loops

A **nested loop** is a loop placed inside another loop. The inner loop
generally completes all its iterations for each iteration of the outer
loop.

### Syntax

``` python
for outer_variable in outer_iterable:
    for inner_variable in inner_iterable:
        # inner loop statements
```

### Example

``` python
for row in range(1, 4):
    for column in range(1, 3):
        print("Row:", row, "Column:", column)
```

Output:

``` text
Row: 1 Column: 1
Row: 1 Column: 2
Row: 2 Column: 1
Row: 2 Column: 2
Row: 3 Column: 1
Row: 3 Column: 2
```

If the outer loop runs `m` times and the inner loop runs `n` times per
outer iteration, the inner body runs `m × n` times.

### Nested `while` loops

``` python
row = 1

while row <= 3:
    column = 1

    while column <= 2:
        print(row, column)
        column += 1

    row += 1
```

Reset the inner counter inside the outer loop when it must start over
for every outer iteration.

### `break` in nested loops

`break` exits only the nearest enclosing loop:

``` python
for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break
        print(i, j)
```

The inner loop stops at `j == 2`, but the outer loop continues.

## 9. The Loop `else` Clause

Python allows an optional `else` clause after a `for` or `while` loop.

The loop's `else` block executes when the loop finishes normally: - A
`for` loop exhausts its iterable. - A `while` loop's condition becomes
false.

The `else` block is skipped if that loop terminates through `break`.

### Syntax

``` python
for item in iterable:
    # loop body
else:
    # runs if the loop was not terminated by break
```

The same structure works with `while`.

### Normal completion

``` python
for number in range(1, 4):
    print(number)
else:
    print("Loop completed normally.")
```

Output:

``` text
1
2
3
Loop completed normally.
```

### Completion through `break`

``` python
for number in range(1, 6):
    if number == 3:
        break
    print(number)
else:
    print("Loop completed normally.")
```

Output:

``` text
1
2
```

The `else` block is skipped because the loop exited through `break`.

### Searching with loop `else`

``` python
numbers = [10, 20, 30, 40]
target = 25

for number in numbers:
    if number == target:
        print("Value found.")
        break
else:
    print("Value not found.")
```

If the target is found, `break` prevents the `else` block. If the loop
finishes without finding it, `else` executes.

Loop `else` is different from `if-else`: it depends on how the loop
terminates, not simply on a condition being true or false.

## 10. Practical Program 1: Multiplication Table

### Objective

Accept a number and print its multiplication table from 1 through 10.

### Requirements

1.  Accept an integer from the user.
2.  Use a loop to multiply it by values from 1 to 10.
3.  Display each calculation clearly.

### Example implementation

``` python
number = int(input("Enter a number: "))

for multiplier in range(1, 11):
    result = number * multiplier
    print(number, "x", multiplier, "=", result)
```

Example output for input `5`:

``` text
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50
```

Test with `0`, a positive number, and a negative number.

Challenge: print tables for every number from 1 to 10 using nested
loops.

## 11. Practical Program 2: Factorial Calculator

The factorial of a non-negative integer `n`, written `n!`, is the
product of all positive integers from 1 through `n`.

\[ n! = n `\times `{=tex}(n-1)
`\times `{=tex}`\cdots `{=tex}`\times 2`{=tex} `\times 1`{=tex} \]

Special case: `0! = 1`.

Examples: - `5! = 5 × 4 × 3 × 2 × 1 = 120` - `3! = 3 × 2 × 1 = 6` -
`1! = 1` - `0! = 1`

### Requirements

1.  Accept an integer.
2.  Reject negative values.
3.  Initialize the result to `1`.
4.  Multiply by each integer from 1 through the input.
5.  Display the result.

### Example using `for`

``` python
number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Factorial is not defined for negative integers.")
else:
    factorial = 1

    for value in range(1, number + 1):
        factorial *= value

    print("Factorial:", factorial)
```

The multiplication accumulator starts at `1`, the identity value for
multiplication. For `number == 0`, `range(1, 1)` has no values, so the
result correctly remains `1`.

### Alternative using `while`

``` python
number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Factorial is not defined for negative integers.")
else:
    factorial = 1
    counter = 1

    while counter <= number:
        factorial *= counter
        counter += 1

    print("Factorial:", factorial)
```

### Test cases

    Input   Expected factorial
  ------- --------------------
      `0`                  `1`
      `1`                  `1`
      `3`                  `6`
      `5`                `120`
      `6`                `720`
     `-2`   Reject as negative

## 12. Practical Program 3: Prime-Number Checker

A **prime number** is an integer greater than 1 that has exactly two
positive divisors: 1 and itself.

Examples: - `2`, `3`, `5`, `7`, and `11` are prime. - `4`, `6`, `8`, and
`9` are not prime. - `0`, `1`, and negative integers are not prime.

### Approach

1.  Accept an integer.
2.  If it is less than or equal to 1, it is not prime.
3.  Otherwise, test possible divisors from 2 through the integer square
    root.
4.  If any divisor divides evenly, the number is not prime.
5.  If no divisor is found, it is prime.

### Why check only up to the square root?

If `n` has a factor greater than its square root, it must have a
corresponding factor smaller than its square root. Therefore, checking
up to the square root is sufficient.

### Example implementation

``` python
number = int(input("Enter an integer: "))

if number <= 1:
    print("Not a prime number.")
else:
    is_prime = True

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime number.")
    else:
        print("Not a prime number.")
```

`is_prime` is a Boolean flag. It begins as `True`; finding a divisor
changes it to `False` and `break` avoids unnecessary checks.

### Alternative using loop `else`

``` python
number = int(input("Enter an integer: "))

if number <= 1:
    print("Not a prime number.")
else:
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            print("Not a prime number.")
            break
    else:
        print("Prime number.")
```

The loop `else` runs when no divisor is found and the loop completes
without `break`.

### Test cases

    Input Expected result
  ------- -----------------
     `-5` Not prime
      `0` Not prime
      `1` Not prime
      `2` Prime
      `3` Prime
      `4` Not prime
      `9` Not prime
     `17` Prime
     `25` Not prime
     `29` Prime

## 13. Practical Program 4: Pattern Programs

Pattern programs help you understand nested loops. Usually: - The outer
loop controls rows. - The inner loop controls what is printed in each
row.

### Pattern 1: Increasing star triangle

Output:

``` text
*
**
***
****
*****
```

Implementation:

``` python
for row in range(1, 6):
    for column in range(row):
        print("*", end="")
    print()
```

`end=""` prevents `print()` from moving to a new line after each star.
The final `print()` moves to the next row.

### Pattern 2: Decreasing star triangle

Output:

``` text
*****
****
***
**
*
```

Implementation:

``` python
for row in range(5, 0, -1):
    for column in range(row):
        print("*", end="")
    print()
```

### Pattern 3: Number triangle

Output:

``` text
1
12
123
1234
12345
```

Implementation:

``` python
for row in range(1, 6):
    for number in range(1, row + 1):
        print(number, end="")
    print()
```

### Pattern 4: Repeated row-number triangle

Output:

``` text
1
22
333
4444
55555
```

Implementation:

``` python
for row in range(1, 6):
    for column in range(row):
        print(row, end="")
    print()
```

### Pattern 5: Square of stars

Output:

``` text
*****
*****
*****
*****
*****
```

Implementation:

``` python
for row in range(5):
    for column in range(5):
        print("*", end="")
    print()
```

### Pattern 6: Right-aligned triangle

Output:

``` text
    *
   **
  ***
 ****
*****
```

Implementation:

``` python
size = 5

for row in range(1, size + 1):
    for space in range(size - row):
        print(" ", end="")

    for star in range(row):
        print("*", end="")

    print()
```

### Pattern-solving strategy

1.  Determine the number of rows.
2.  Identify what changes from one row to the next.
3.  Decide what the outer loop controls.
4.  Decide what the inner loop controls.
5.  Determine whether leading spaces are needed.
6.  Trace the first, middle, and last rows before coding.

## 14. Common Mistakes

1.  **Forgetting that `range()` excludes `stop`.** `range(1, 5)`
    produces 1 through 4. Use `range(1, 6)` to include 5.
2.  **Creating an infinite `while` loop.** Ensure the loop's
    condition-related state changes so the condition can eventually
    become false.
3.  **Using the wrong factorial boundary.** Use `range(1, number + 1)`
    to include the input number.
4.  **Starting a multiplication accumulator at zero.** Multiplying by
    zero always gives zero. Start factorial at `1`.
5.  **Treating 1 as prime.** A prime has exactly two positive divisors;
    1 has only one.
6.  **Not resetting an inner `while` counter.** Initialize it inside the
    outer loop when it must restart each time.
7.  **Assuming `break` exits all nested loops.** It exits only the
    nearest enclosing loop.
8.  **Confusing `continue` with `break`.** `continue` skips one
    iteration; `break` terminates the loop.
9.  **Confusing `pass` with `continue`.** `pass` does nothing; the rest
    of the iteration still runs.
10. **Misunderstanding loop `else`.** It runs after normal completion
    and is skipped if that loop exits through `break`.
11. **Forgetting the newline in pattern programs.** Use `print()` after
    each row when printing symbols with `end=""`.
12. **Using an incorrect prime-checking boundary.**
    `range(2, int(number ** 0.5) + 1)` includes the integer square-root
    boundary when applicable.

## 15. Independent Practice Questions --- `practice.py`

Write your own solutions. These are problem statements, not solutions.

### Section A: Basic `for` Loops and `range()`

1.  Print all integers from 1 to 20.
2.  Print all even numbers from 1 to 50.
3.  Print all odd numbers from 1 to 50.
4.  Print numbers from 10 down to 1.
5.  Print multiples of 5 between 5 and 100.
6.  Take `n` and print all numbers from 1 to `n`.
7.  Take a string and print each character on a separate line.
8.  Take a list of numbers and calculate its sum using a loop without
    `sum()`.
9.  Count the characters in a string using a loop without `len()`.
10. Calculate the sum of all integers from 1 to `n`.

### Section B: `while` Loops

11. Print numbers from 1 to 10 using `while`.
12. Print numbers from 10 down to 1 using `while`.
13. Count the digits of an integer by repeatedly dividing it by 10.
    Handle zero.
14. Reverse the digits of an integer using `while`.
15. Calculate the sum of an integer's digits using `while`.
16. Keep asking for a password until the correct password is entered.
17. Keep accepting numbers until the user enters 0, then display their
    total.
18. Build a number-guessing loop using a predefined secret number.
    Continue until the guess is correct.

### Section C: Loop-Control Statements

19. Print numbers from 1 to 20, but stop when the number reaches 12. Use
    `break`.
20. Print numbers from 1 to 20 while skipping multiples of 3. Use
    `continue`.
21. Search for a target value in a list and stop when it is found.
22. Accept numbers from the user and stop when a negative number is
    entered.
23. Use `pass` for a particular condition and observe that the remaining
    statements still execute.
24. Find the first number divisible by both 7 and 11 within a specified
    range, then stop searching.

### Section D: Nested Loops and Patterns

25. Print a 5 × 5 square of stars.
26. Print an increasing right triangle of stars.
27. Print a decreasing right triangle of stars.
28. Print a number triangle where each row contains numbers from 1 up to
    the row number.
29. Print a triangle where each row repeats its row number.
30. Print a right-aligned star triangle.
31. Print a multiplication-table grid for numbers 1 through 10 using
    nested loops.
32. Print all coordinate pairs `(row, column)` for a 3 × 3 grid.

### Section E: Loop `else`

33. Search for an item in a list using `for-else`. Display whether it
    was found.
34. Check whether a number is prime using a loop `else` clause.
35. Use loop `else` to check whether a list contains any negative
    numbers. Stop early if one is found.
36. Search for a character in a string and use `else` to report when it
    is absent.

### Section F: Problem-Solving Challenges

37. Build a multiplication table for a number entered by the user.
38. Calculate the factorial of a non-negative integer using `for`.
39. Calculate the factorial of a non-negative integer using `while`.
40. Build a prime-number checker that handles numbers less than or equal
    to 1.
41. Print all prime numbers between 1 and a user-provided upper limit.
42. Find all factors of a positive integer.
43. Check whether a number is perfect: it equals the sum of its positive
    divisors excluding itself.
44. Check whether a number is an Armstrong number: for a `k`-digit
    integer, compare it with the sum of each digit raised to `k`.
45. Generate the Fibonacci sequence for a user-provided number of terms.
46. Find the greatest common divisor (GCD) of two positive integers
    using a loop.
47. Count the vowels in a string using a loop.
48. Create a menu-driven program that repeats until the user chooses the
    exit option.

## 16. Interview and Revision Questions

1.  What is a loop, and why is it used?
2.  What is the difference between `for` and `while`?
3.  What is an iterable?
4.  What does `range(5)` generate?
5.  What is the difference between `range(5)` and `range(1, 5)`?
6.  Why is the stop value excluded from `range()`?
7.  What happens if the step argument is zero?
8.  How can `range()` generate numbers in descending order?
9.  What causes an infinite `while` loop?
10. What is the difference between `break` and `continue`?
11. What does `pass` do?
12. Does `pass` skip the current iteration?
13. What is a nested loop?
14. How many times does an inner loop execute if the outer loop runs 4
    times and the inner loop runs 3 times per outer iteration?
15. Does `break` exit all nested loops?
16. What is the purpose of a loop `else` clause?
17. When does a loop's `else` block execute?
18. Does loop `else` execute when the loop exits through `break`?
19. Why is `0!` equal to 1?
20. Why is 1 not a prime number?
21. Why is it sufficient to test prime divisors up to the square root?
22. What is an accumulator variable?
23. Why should a multiplication accumulator usually start at 1?
24. What is the purpose of `end=""` in pattern programs?
25. How would you choose between `for` and `while` for a problem?

## 17. Quick Revision Summary

  -----------------------------------------------------------------------
  Concept                             Key point
  ----------------------------------- -----------------------------------
  Loop                                Repeats a block of code

  `for`                               Iterates over an iterable

  `while`                             Repeats while a condition is true

  `range(stop)`                       Integers from 0 up to, but
                                      excluding, stop

  `range(start, stop)`                Integers from start up to, but
                                      excluding, stop

  `range(start, stop, step)`          Integers generated using the
                                      specified step

  `break`                             Exits the nearest enclosing loop

  `continue`                          Skips the rest of the current
                                      iteration

  `pass`                              Does nothing

  Nested loop                         A loop inside another loop

  Loop `else`                         Runs when the loop finishes without
                                      `break`

  Accumulator                         Variable that collects a running
                                      result
  -----------------------------------------------------------------------

### Key reminders

-   `range()` excludes its stop value and cannot use a zero step.
-   A `while` loop needs a condition that can eventually become false
    unless it is intentionally continuous.
-   `break` exits the nearest enclosing loop.
-   `continue` skips the current iteration.
-   `pass` does not alter normal loop flow.
-   In nested loops, the inner loop generally completes for each outer
    iteration.
-   Loop `else` is skipped when that loop exits through `break`.
-   Use `1` as the initial value for a multiplication accumulator such
    as factorial.
-   A prime number is greater than 1 and has exactly two positive
    divisors.



