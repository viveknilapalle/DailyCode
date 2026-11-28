# Operators and Expressions (Python)

## 1. Operators, operands, and expressions

An **operator** is a symbol or keyword that performs an operation on one
or more values. An **operand** is a value on which the operator acts.

In `10 + 20`, `+` is the operator and `10`, `20` are operands.

An **expression** is a combination of values, variables, operators, and
function calls that Python evaluates to produce a value.

``` python
10 + 20
price * quantity
marks >= 35
```

An expression can be part of a statement:

``` python
total = price * quantity
```

Here, `price * quantity` is the expression and the complete line is an
assignment statement.

### Operator categories in this lesson

  -----------------------------------------------------------------------
  Category                Purpose                 Operators
  ----------------------- ----------------------- -----------------------
  Arithmetic              Mathematical            `+`, `-`, `*`, `/`,
                          calculations            `//`, `%`, `**`

  Comparison              Compare values          `==`, `!=`, `>`, `<`,
                                                  `>=`, `<=`

  Assignment              Assign or update values `=`, `+=`, `-=`, `*=`,
                                                  etc.

  Logical                 Combine or invert       `and`, `or`, `not`
                          conditions              

  Membership              Test whether an item is `in`, `not in`
                          present                 

  Identity                Test whether references `is`, `is not`
                          point to the same       
                          object                  
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 2. Arithmetic operators

Assume `a = 10` and `b = 3`.

### 2.1 Addition (`+`)

Adds numeric values. It can also concatenate compatible sequences such
as strings and lists.

``` python
print(10 + 3)            # 13
print("Daily" + "Code")  # DailyCode
print([1, 2] + [3, 4])   # [1, 2, 3, 4]
```

### 2.2 Subtraction (`-`)

Subtracts the right operand from the left operand.

``` python
print(10 - 3)  # 7
print(3 - 10)  # -7
```

### 2.3 Multiplication (`*`)

Multiplies numeric values. It can repeat sequences when multiplied by an
integer.

``` python
print(10 * 3)       # 30
print("Hi " * 3)    # Hi Hi Hi
print([1, 2] * 2)   # [1, 2, 1, 2]
```

### 2.4 True division (`/`)

Performs true division. With ordinary integer operands, it returns a
float even when the result is mathematically whole.

``` python
print(10 / 2)  # 5.0
print(10 / 3)  # 3.3333333333333335
```

A zero divisor raises `ZeroDivisionError`.

### 2.5 Floor division (`//`)

Divides and rounds the result down to the nearest integer value. The
result can be an `int` or `float`, depending on the operands.

``` python
print(10 // 3)    # 3
print(10.0 // 3)  # 3.0
print(-10 // 3)   # -4
```

**Important:** Floor division rounds toward negative infinity, not
toward zero. Therefore, `-10 // 3` is `-4`.

### 2.6 Modulo (`%`)

Returns the remainder after division.

``` python
print(10 % 3)    # 1
print(10 % 2)    # 0
print(-10 % 3)   # 2
```

For integer operands, the remainder has the sign of the divisor (or is
zero). Modulo by zero raises `ZeroDivisionError`.

A common use is testing even and odd integers:

``` python
number = 8
print(number % 2)  # 0
```

-   `number % 2 == 0` means even.
-   Otherwise, the integer is odd.

### 2.7 Exponentiation (`**`)

Raises the left operand to the power of the right operand.

``` python
print(2 ** 3)    # 8
print(5 ** 2)    # 25
print(9 ** 0.5)  # 3.0
```

Exponentiation is right-associative:

``` python
print(2 ** 3 ** 2)  # 512; evaluated as 2 ** (3 ** 2)
```

### 2.8 Arithmetic operator reference

  Operator   Operation        Example     Result
  ---------- ---------------- ----------- ------------
  `+`        Addition         `10 + 3`    `13`
  `-`        Subtraction      `10 - 3`    `7`
  `*`        Multiplication   `10 * 3`    `30`
  `/`        True division    `10 / 3`    `3.333...`
  `//`       Floor division   `10 // 3`   `3`
  `%`        Modulo           `10 % 3`    `1`
  `**`       Exponentiation   `10 ** 3`   `1000`

Remember:

-   `/` and `//` are different.
-   `//` floors toward negative infinity.
-   `%` is useful for divisibility checks.
-   `**` performs exponentiation; `^` does not.
-   Division and modulo by zero raise `ZeroDivisionError`.
-   Unsupported operand combinations can raise `TypeError`.

------------------------------------------------------------------------

## 3. Comparison operators

Comparison operators compare values and produce `True` or `False`.

Assume `a = 10` and `b = 5`.

  Operator   Meaning                    Example     Result
  ---------- -------------------------- ----------- ---------
  `==`       Equal to                   `a == b`    `False`
  `!=`       Not equal to               `a != b`    `True`
  `>`        Greater than               `a > b`     `True`
  `<`        Less than                  `a < b`     `False`
  `>=`       Greater than or equal to   `a >= 10`   `True`
  `<=`       Less than or equal to      `b <= 5`    `True`

### 3.1 Assignment (`=`) vs equality (`==`)

``` python
age = 20          # Assign a value
print(age == 20)  # Compare values
```

`=` assigns; `==` tests equality.

### 3.2 Chained comparisons

Python allows comparisons to be chained:

``` python
age = 22
print(18 <= age <= 60)  # True
```

This has the same logical meaning as:

``` python
18 <= age and age <= 60
```

Example of validating a range:

``` python
marks = 75
print(0 <= marks <= 100)  # True
```

### 3.3 String comparisons

Strings are compared lexicographically using character code points.
Comparisons are case-sensitive.

``` python
print("apple" == "apple")  # True
print("apple" < "banana")  # True
print("Python" == "python")  # False
```

For case-insensitive comparison, normalize both strings:

``` python
first = "Python"
second = "python"

print(first.casefold() == second.casefold())  # True
```

### 3.4 Comparing different types

Some mixed numeric comparisons are supported:

``` python
print(5 == 5.0)  # True
print(5 < 6.5)   # True
```

Ordering unrelated types may raise `TypeError`:

``` python
# print(5 < "10")  # TypeError
```

------------------------------------------------------------------------

## 4. Assignment operators

Assignment binds a name to a value. Augmented assignment updates a
target using an operation.

### 4.1 Basic assignment

``` python
name = "Vivek"
marks = 90
```

Python evaluates the right-hand expression and assigns its result to the
target on the left.

### 4.2 Multiple assignment and unpacking

``` python
a, b, c = 10, 20, 30
print(a, b, c)
```

The number of targets and unpacked values must match.

Values can be swapped without a temporary variable:

``` python
a = 10
b = 20
a, b = b, a
```

### 4.3 Chained assignment

``` python
x = y = z = 0
```

All names are bound to the same object. This is especially important for
mutable objects:

``` python
first = second = []
first.append("Python")

print(second)  # ['Python']
```

Both names refer to the same list. Create separate lists separately if
independent mutation is required.

### 4.4 Augmented assignment

  Operator   Purpose                   Example
  ---------- ------------------------- -----------
  `+=`       Add and assign            `x += 5`
  `-=`       Subtract and assign       `x -= 5`
  `*=`       Multiply and assign       `x *= 5`
  `/=`       Divide and assign         `x /= 5`
  `//=`      Floor-divide and assign   `x //= 5`
  `%=`       Modulo and assign         `x %= 5`
  `**=`      Power and assign          `x **= 2`

Example:

``` python
score = 10
score += 5
print(score)  # 15

score *= 2
print(score)  # 30

score -= 10
print(score)  # 20
```

For immutable numeric values, augmented assignment behaves much like
calculating a result and assigning it back. For mutable objects, it may
update the object in place where supported:

``` python
numbers = [1, 2]
numbers += [3, 4]
print(numbers)  # [1, 2, 3, 4]
```

------------------------------------------------------------------------

## 5. Logical operators

Logical operators combine conditions or invert truth values.

### 5.1 `and`

With Boolean operands, `and` is true only if both operands are true.

  A       B       `A and B`
  ------- ------- -----------
  False   False   False
  False   True    False
  True    False   False
  True    True    True

``` python
age = 25
has_id = True
print(age >= 18 and has_id)  # True
```

### 5.2 `or`

With Boolean operands, `or` is true if at least one operand is true.

  A       B       `A or B`
  ------- ------- ----------
  False   False   False
  False   True    True
  True    False   True
  True    True    True

``` python
is_weekend = True
is_holiday = False
print(is_weekend or is_holiday)  # True
```

### 5.3 `not`

`not` reverses truthiness and returns a Boolean.

  A       `not A`
  ------- ---------
  False   True
  True    False

``` python
is_raining = False
print(not is_raining)  # True
```

### 5.4 Truthy and falsy values

Common falsy values include:

-   `False` and `None`
-   Numeric zero: `0`, `0.0`, `0j`
-   Empty strings and collections: `""`, `[]`, `()`, `{}`, `set()`,
    `range(0)`

Most other objects are truthy. `bool(value)` can be used to inspect
truth-value behavior.

### 5.5 Short-circuit evaluation

Python evaluates logical expressions from left to right and may skip the
right operand when the result is already determined.

-   `A and B`: if `A` is falsy, Python returns `A` without evaluating
    `B`.
-   `A or B`: if `A` is truthy, Python returns `A` without evaluating
    `B`.

``` python
print(False and 10 / 0)  # False; right side is skipped
print(True or 10 / 0)    # True; right side is skipped
```

Short-circuiting can make condition checks safer:

``` python
name = ""

if name and name[0] == "A":
    print("Name starts with A")
```

The index operation is not evaluated if `name` is empty.

### 5.6 `and` and `or` return operands

Unlike `not`, `and` and `or` do not necessarily return Boolean values.
They return one of their operands according to short-circuit rules.

``` python
print(0 and "Python")        # 0
print("Hello" and "Python")  # Python
print("" or "Guest")         # Guest
print("Admin" or "Guest")    # Admin
```

------------------------------------------------------------------------

## 6. Membership operators

Membership operators test whether a value is present in a container or
sequence.

### 6.1 `in`

Returns `True` if the item is found.

``` python
languages = ["Python", "Java", "C++"]

print("Python" in languages)  # True
print("PHP" in languages)     # False
```

### 6.2 `not in`

Returns `True` if the item is not found.

``` python
numbers = [10, 20, 30]

print(40 not in numbers)  # True
print(20 not in numbers)  # False
```

### 6.3 Membership in strings

For strings, membership checks whether a substring occurs in the string.
It is case-sensitive.

``` python
message = "Learn Python every day"

print("Python" in message)  # True
print("Java" in message)    # False
print("python" in message)  # False
```

### 6.4 Membership in dictionaries

Dictionary membership checks keys by default, not values.

``` python
student = {
    "name": "Vivek",
    "age": 23,
    "marks": 90
}

print("name" in student)            # True
print("Vivek" in student)           # False
print("Vivek" in student.values())  # True
```

Use `.keys()` or `.values()` when you want to make the intention
explicit.

### 6.5 Performance note

Lists and tuples generally search elements sequentially. Sets and
dictionaries use hash-based lookup in typical cases. String membership
searches for a substring. Actual performance depends on the data and
object.

------------------------------------------------------------------------

## 7. Identity operators

Identity operators check whether two references point to the **same
object**. They do not merely check whether values are equal.

### 7.1 `is`

Returns `True` if both operands refer to the same object.

``` python
a = [1, 2, 3]
b = a

print(a is b)  # True
```

### 7.2 `is not`

Returns `True` if the operands refer to different objects.

``` python
a = [1, 2, 3]
b = [1, 2, 3]

print(a is not b)  # True
```

### 7.3 Identity (`is`) vs equality (`==`)

``` python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True: equal contents
print(a is b)  # False: separate objects

print(a == c)  # True
print(a is c)  # True: same object
```

  Operator   Checks
  ---------- ---------------------------
  `==`       Value equality
  `is`       Object identity
  `!=`       Value inequality
  `is not`   Different object identity

### 7.4 When to use identity

A common recommended use is checking against `None`:

``` python
result = None

if result is None:
    print("No result available")
```

Use `==` for ordinary value comparisons:

``` python
status = "success"

if status == "success":
    print("Completed")
```

Do not use `is` as a replacement for `==` when comparing strings,
numbers, or collection contents. Interning and implementation
optimizations can make identity observations for some immutable values
surprising.

------------------------------------------------------------------------

## 8. Operator precedence and expression evaluation

**Operator precedence** determines how operators are grouped when an
expression contains multiple operators. Parentheses can make the
intended grouping explicit.

### 8.1 Precedence example

``` python
result = 10 + 5 * 2
print(result)  # 20
```

Multiplication has higher precedence than addition:

1.  `5 * 2` is evaluated first.
2.  `10 + 10` is evaluated next.
3.  The result is `20`.

Parentheses change the grouping:

``` python
result = (10 + 5) * 2
print(result)  # 30
```

### 8.2 Focused precedence table (high to low)

  -----------------------------------------------------------------------
  Precedence              Operators / constructs  Description
  ----------------------- ----------------------- -----------------------
  Highest                 `( ... )`               Parenthesized
                                                  expressions / grouping

                          `**`                    Exponentiation

                          `+x`, `-x`              Unary plus and minus

                          `*`, `@`, `/`, `//`,    Multiplication, matrix
                          `%`                     multiplication,
                                                  division, floor
                                                  division, modulo

                          `+`, `-`                Addition and
                                                  subtraction

                          `<`, `<=`, `>`, `>=`,   Comparisons,
                          `!=`, `==`, `in`,       membership, identity
                          `not in`, `is`,         
                          `is not`                

                          `not`                   Logical NOT

                          `and`                   Logical AND

                          `or`                    Logical OR

  Lowest in this table    `if ... else`           Conditional expression
  -----------------------------------------------------------------------

This is a focused table for Day 03, not the complete Python precedence
table. Other operators and constructs are covered in later topics.

### 8.3 Associativity

Associativity determines grouping when operators have the same
precedence, except where Python defines special behavior.

Most arithmetic operators at the same precedence group from left to
right:

``` python
print(20 - 5 - 3)  # 12; grouped as (20 - 5) - 3
```

Exponentiation groups from right to left:

``` python
print(2 ** 3 ** 2)  # 512; grouped as 2 ** (3 ** 2)
```

### 8.4 Unary minus and exponentiation

Exponentiation binds more tightly than a unary minus on its left:

``` python
print(-2 ** 2)    # -4
print((-2) ** 2)  # 4
```

The first expression means `-(2 ** 2)`. Use parentheses when the
negative number itself should be raised to a power.

### 8.5 Parentheses improve readability

``` python
average = (maths + science + english) / 3
eligible = (age >= 18) and (marks >= 50)
```

Prefer clear expressions over relying on readers to mentally calculate
precedence.

------------------------------------------------------------------------

## 9. Useful built-in functions for calculations

These are functions, not operators. They are useful when writing
calculator and numeric programs.

### 9.1 `abs()`

Returns the absolute value (magnitude) of a number.

**Syntax:** `abs(number)`

-   `number` (required): numeric value.
-   Returns a non-negative magnitude.
-   For a complex number, returns its magnitude as a float.

``` python
print(abs(-10))   # 10
print(abs(-5.5))  # 5.5
print(abs(7))     # 7
```

### 9.2 `round()`

Rounds a number to a specified number of decimal digits.

**Syntax:** `round(number, ndigits=None)`

-   `number` (required): value to round.
-   `ndigits` (optional): number of decimal places; defaults to `None`.
-   Returns an integer if `ndigits` is omitted or `None`; otherwise
    returns a value rounded to the requested precision.

``` python
print(round(3.14159))     # 3
print(round(3.14159, 2))  # 3.14
print(round(125.678, 1))  # 125.7
```

Python uses **round-half-to-even** for exact halfway cases:

``` python
print(round(2.5))  # 2
print(round(3.5))  # 4
```

Floating-point values are binary approximations, so some decimal-looking
halfway values may not be represented exactly.

### 9.3 `divmod()`

Returns the quotient and remainder together as a tuple.

**Syntax:** `divmod(a, b)`

-   `a` (required): dividend.
-   `b` (required): divisor; must not be zero.
-   Returns `(a // b, a % b)`.

``` python
print(divmod(10, 3))  # (3, 1)
print(divmod(20, 5))  # (4, 0)
```

### 9.4 `pow()`

Raises a number to a power.

**Syntax:** `pow(base, exp, mod=None)`

-   `base` (required): base value.
-   `exp` (required): exponent.
-   `mod` (optional): if supplied, performs modular exponentiation for
    supported integer arguments.
-   Returns the power or modular power.

``` python
print(pow(2, 3))     # 8
print(pow(5, 2))     # 25
print(pow(2, 3, 3))  # 2
```

The three-argument form is useful for efficient modular exponentiation.
The modulus must not be zero.

### 9.5 `sum()`

Returns the sum of items in an iterable.

**Syntax:** `sum(iterable, start=0)`

-   `iterable` (required): iterable containing numeric values.
-   `start` (optional): initial value; defaults to `0`.
-   Returns the total.

``` python
marks = [80, 90, 85]

print(sum(marks))      # 255
print(sum(marks, 10))  # 265
```

`sum()` is intended for numeric summation, not string concatenation.

------------------------------------------------------------------------

## 10. Practical task 1 --- Basic calculator

### Problem statement

Create a command-line calculator that accepts two numbers and an
operator, performs the selected arithmetic operation, and displays the
result.

**Requirements:**

1.  Ask for the first number.
2.  Ask for an arithmetic operator.
3.  Ask for the second number.
4.  Support `+`, `-`, `*`, `/`, `//`, `%`, and `**`.
5.  Display the calculated result.
6.  Handle division or modulo by zero.
7.  Display a useful message for an unsupported operator.

**Suggested program flow:**

``` text
Start
  |
Read first number
  |
Read operator
  |
Read second number
  |
Check selected operator
  |
Perform operation (check zero divisor where needed)
  |
Display result or error
  |
End
```

**Concepts applied:** `input()`, numeric conversion, arithmetic
operators, comparisons, and conditional logic.

**Safety note:** Use explicit operator selection with `if` / `elif`
conditions. Do not use `eval()` to execute user-provided input; it can
execute arbitrary Python code.

------------------------------------------------------------------------

## 11. Practical task 2 --- Even or odd checker

### Problem statement

Create a program that accepts an integer and determines whether it is
even or odd.

**Requirements:**

1.  Accept an integer.
2.  Calculate its remainder after division by `2` using `%`.
3.  If the remainder is zero, display that the number is even.
4.  Otherwise, display that it is odd.

**Core rule:**

``` text
number % 2 == 0  -> Even
number % 2 != 0  -> Odd
```

Test with a positive even number, positive odd number, zero, negative
even number, and negative odd number.

------------------------------------------------------------------------

## 12. Independent practice questions for `practice.py`

Create your solutions in this day's `practice.py`. Attempt them
independently; solutions are intentionally not included.

### A. Arithmetic operators

1.  Accept two numbers and display their sum, difference, product, true
    division, floor division, and remainder.
2.  Accept a number and display its square and cube using `**`.
3.  Accept the total number of items and the number of items per box.
    Display the number of full boxes and remaining items.
4.  Accept a number of seconds and convert it into whole minutes and
    remaining seconds using `//` and `%`.
5.  Explore floor division and modulo with positive and negative
    integers. Record your observations.

### B. Comparison operators

6.  Accept two numbers and display the result of all six comparison
    operators.
7.  Accept an age and check whether it falls within a specified range
    using a chained comparison.
8.  Accept two words and compare them for equality and lexicographic
    order.
9.  Accept a score and check whether it is within the valid range of 0
    to 100.

### C. Assignment operators

10. Start with a balance and apply a deposit and withdrawal using
    augmented assignment.
11. Start with a number and successively apply `+=`, `-=`, `*=`, `//=`,
    and `%=`. Print the value after each operation.
12. Demonstrate multiple assignment by swapping two values without a
    temporary variable.
13. Demonstrate the difference between assigning the same mutable list
    to two names and creating separate lists.

### D. Logical operators

14. Accept an age and a Boolean value indicating whether the person has
    an identity card. Check whether both entry requirements are
    satisfied.
15. Accept a number and check whether it is within a range using `and`.
16. Check whether a given day is a weekend or a holiday using `or`.
17. Use `not` to reverse a Boolean condition.
18. Demonstrate short-circuit behavior with expressions whose second
    part would raise an error if evaluated.
19. Demonstrate that `and` and `or` can return operands rather than only
    `True` or `False`.

### E. Membership operators

20. Check whether a programming language entered by the user exists in a
    predefined list.
21. Check whether a character exists in a user-provided string.
22. Check whether a key and a value exist in a dictionary using the
    appropriate membership checks.
23. Use `not in` to check whether an item is absent from a collection.

### F. Identity operators

24. Create two lists with identical contents and compare them using both
    `==` and `is`.
25. Assign one list to a second variable and compare their identity.
26. Create a variable containing `None` and check it using `is None`.
27. Demonstrate why `is` should not be used for ordinary string or
    number value comparisons.

### G. Precedence and built-in functions

28. Predict the result of expressions containing multiple arithmetic
    operators, then run the code to verify.
29. Add parentheses to change the result of an expression.
30. Compare `-2 ** 2` and `(-2) ** 2`.
31. Use `abs()` to calculate the distance between two numeric values.
32. Use `round()` to display a calculated percentage to two decimal
    places.
33. Use `divmod()` to split a total number of seconds into minutes and
    seconds.
34. Use `pow()` to calculate a power and a modular power.
35. Use `sum()` to calculate the total of a list of numbers.

### Challenge

36. Build a menu-driven calculator that allows the user to select an
    operation, enter values, and perform calculations repeatedly.
    Include handling for invalid operators and division by zero. You may
    use loops and conditional statements as needed.

------------------------------------------------------------------------

## 13. Common mistakes and warnings

  -----------------------------------------------------------------------
  Mistake                             Correct understanding
  ----------------------------------- -----------------------------------
  Using `^` for powers                Use `**` for exponentiation

  Assuming `/` returns an integer     `/` performs true division

  Assuming `//` truncates toward zero `//` floors toward negative
                                      infinity

  Using `=` in a comparison           Use `==` to compare values

  Using `is` to compare string        Use `==` for value equality
  contents                            

  Assuming `and` and `or` always      They return one of their operands
  return Booleans                     

  Assuming `in` checks dictionary     Dictionary membership checks keys
  values                              by default

  Ignoring division by zero           `/`, `//`, and `%` with a zero
                                      divisor raise `ZeroDivisionError`

  Assuming every type can be ordered  Some mixed-type comparisons raise
  against every other type            `TypeError`

  Using `eval()` for calculator input Select operations explicitly; do
                                      not execute arbitrary user input
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 14. Quick revision sheet

### Operator reference

  -----------------------------------------------------------------------
  Category                Operators               Main purpose
  ----------------------- ----------------------- -----------------------
  Arithmetic              `+`, `-`, `*`, `/`,     Mathematical
                          `//`, `%`, `**`         calculations

  Comparison              `==`, `!=`, `>`, `<`,   Compare values
                          `>=`, `<=`              

  Assignment              `=`, `+=`, `-=`, `*=`,  Assign and update
                          `/=`, `//=`, `%=`,      variables
                          `**=`                   

  Logical                 `and`, `or`, `not`      Combine or reverse
                                                  conditions

  Membership              `in`, `not in`          Test membership

  Identity                `is`, `is not`          Test object identity
  -----------------------------------------------------------------------

### Essential distinctions

-   `=` assigns; `==` compares values.
-   `==` checks equality; `is` checks identity.
-   `/` performs true division; `//` performs floor division.
-   `%` returns a remainder; `**` performs exponentiation.
-   `and` and `or` use short-circuit evaluation.
-   `not` reverses truthiness and returns a Boolean.
-   `in` checks membership; for dictionaries it checks keys by default.
-   Parentheses can make expression evaluation explicit.

------------------------------------------------------------------------

## 15. Interview and conceptual revision questions

1.  What is an operator? What is an operand?
2.  What is an expression in Python?
3.  What is the difference between `/` and `//`?
4.  How does modulo work with negative numbers?
5.  What is the difference between `==` and `is`?
6.  What is the difference between assignment (`=`) and equality (`==`)?
7.  What are augmented assignment operators?
8.  What is short-circuit evaluation?
9.  Do `and` and `or` always return Boolean values?
10. What is the difference between `and` and `or`?
11. What is the difference between `in` and `is`?
12. How does membership testing work with dictionaries?
13. What is operator precedence?
14. What is associativity?
15. Why does `2 ** 3 ** 2` evaluate from the right?
16. Why does `-2 ** 2` differ from `(-2) ** 2`?
17. What happens when a program divides by zero?
18. What does `divmod()` return?
19. How does `round()` handle exact halfway cases?
20. Why should `eval()` be avoided in a user-input calculator?

------------------------------------------------------------------------

## 16. Completion checklist

-   [ ] Understand operators, operands, and expressions.
-   [ ] Practice all arithmetic operators.
-   [ ] Understand true division, floor division, and modulo, including
    negative operands.
-   [ ] Practice all comparison operators and chained comparisons.
-   [ ] Understand basic, multiple, and augmented assignment.
-   [ ] Practice `and`, `or`, and `not`.
-   [ ] Understand short-circuit evaluation and operand-return behavior.
-   [ ] Practice `in` and `not in` with strings, lists, and
    dictionaries.
-   [ ] Understand `is` and `is not` compared with `==`.
-   [ ] Learn operator precedence and associativity.
-   [ ] Practice `abs()`, `round()`, `divmod()`, `pow()`, and `sum()`.
-   [ ] Complete the basic calculator.
-   [ ] Complete the even/odd checker.
-   [ ] Attempt the independent practice questions.
-   [ ] Revise the interview questions.
-   [ ] Commit the notes and code to Git.

------------------------------------------------------------------------

## 17. Suggested Git commit

After completing your notes and practice programs:

``` powershell
git add .
git commit -m "Day 03: Learn Python operators and expressions"
git push
```

**Learning principle:** Understand the operation, predict the result,
run the code, and explain why Python produced that result.

*One day. One concept. One small improvement.*
