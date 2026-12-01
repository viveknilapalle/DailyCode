# Day 06 --- Strings

## 1. Learning Objectives

By the end of this lesson, you should be able to: - Create strings and
understand their representation. - Use positive and negative indexing. -
Extract text using slicing. - Explain string immutability. - Use
`split()`, `join()`, `strip()`, `replace()`, `find()`, `startswith()`,
and `endswith()`. - Format output using f-strings and `str.format()`. -
Reverse strings, count vowels, check palindromes, and normalize input.

## 2. Introduction to Strings

A **string** is an ordered, immutable sequence of Unicode characters.
Python represents strings using the built-in `str` type. Strings can
contain letters, digits, spaces, punctuation, and Unicode characters.

``` python
name = "Python"
message = 'Welcome to Python!'
code = "A123"
empty_text = ""
print(type(code))  # <class 'str'>
```

A string containing digits, such as `"123"`, is still text; it is not
the integer `123`.

### Creating strings

Python supports single, double, and triple quotes:

``` python
single = 'Python'
double = "Python"
paragraph = """Python is useful for automation,
data analysis, and web development."""
```

Use the quote style that makes the text easiest to read:

``` python
sentence = "It's a beautiful day."
quote = 'She said, "Hello!"'
```

Triple quotes can create multiline strings and are commonly used for
docstrings.

### Escape sequences

A backslash introduces an escape sequence.

  Sequence   Meaning
  ---------- -----------------
  `\n`       New line
  `\t`       Horizontal tab
  `\\`       Backslash
  `\'`       Single quote
  `\"`       Double quote
  `\r`       Carriage return
  `\b`       Backspace

``` python
print("Hello\nPython")
print("Name:\tVivek")
print("Path separator: \\")
```

### Raw strings

A raw string uses the `r` or `R` prefix. Backslashes are generally
treated literally rather than as escape sequences.

``` python
path = r"C:\Users\Student\Documents"
print(path)
```

Raw strings are useful for Windows paths and regular-expression
patterns. A raw string literal cannot end with an odd number of
backslashes.

## 3. String Indexing

A string is an ordered sequence, and each character has an index. Python
uses zero-based indexing.

``` python
language = "PYTHON"
```

  Character           P    Y    T    H    O    N
  ---------------- ---- ---- ---- ---- ---- ----
  Positive index      0    1    2    3    4    5
  Negative index     -6   -5   -4   -3   -2   -1

### Positive indexing

``` python
print(language[0])  # P
print(language[2])  # T
print(language[5])  # N
```

### Negative indexing

Negative indices count from the end. The last character is at index
`-1`.

``` python
print(language[-1])  # N
print(language[-2])  # O
print(language[-6])  # P
```

Accessing an index outside the valid range raises `IndexError`:

``` python
# language[10]  # IndexError
```

### The `len()` built-in

Syntax: `len(object)`

-   Argument: an object whose length is supported.
-   Return value: an integer count.
-   For strings, spaces and punctuation are counted too.

``` python
text = "Hello Python"
print(len(text))  # 12
print(len(""))    # 0
```

## 4. String Slicing

Slicing extracts part of a string without changing the original.

### Syntax

``` python
string[start:stop:step]
```

  Component   Meaning
  ----------- ----------------------------------------------------
  `start`     First index selected; included
  `stop`      Boundary index; excluded
  `step`      Distance between selected indices; defaults to `1`

### Examples

``` python
text = "PYTHON"

print(text[0:3])   # PYT
print(text[2:5])   # THO
print(text[1:])    # YTHON
print(text[:4])    # PYTH
print(text[:])     # PYTHON
print(text[::2])   # PTO
print(text[1::2])  # YHN
```

### Negative slicing

``` python
print(text[-3:])   # HON
print(text[:-2])   # PYTH
print(text[-5:-2]) # YTH
```

### Reversing with slicing

A negative step moves backwards:

``` python
text = "Python"
print(text[::-1])  # nohtyP
```

### Slicing boundaries and rules

``` python
text = "Python"
print(text[0:100])  # Python
print(text[10:20])  # empty string
```

Unlike direct indexing, slices outside the string boundaries are
adjusted rather than raising `IndexError`.

Remember: - Start is included; stop is excluded. - Default step is
`1`. - Step cannot be `0`; that raises `ValueError`. - Negative indices
count from the end. - Negative step moves backwards. - Slicing returns a
new string.

## 5. String Immutability

Strings are **immutable**: their characters cannot be changed in place
after the string is created.

Incorrect:

``` python
language = "Python"
# language[0] = "J"  # TypeError
```

Create a new string instead:

``` python
language = "Python"
language = "J" + language[1:]
print(language)  # Jython
```

String methods also return new strings rather than modifying the
original:

``` python
message = "hello"
upper_message = message.upper()

print(message)        # hello
print(upper_message)  # HELLO
```

Immutability prevents in-place character changes and means operations
that transform text produce new string values.

## 6. Common String Operators

### Concatenation: `+`

``` python
first = "Hello"
second = "Python"
result = first + " " + second
print(result)  # Hello Python
```

Both operands must be strings. Convert other types when necessary:

``` python
age = 21
message = "Age: " + str(age)
```

### Repetition: `*`

``` python
print("Hi! " * 3)
```

### Membership: `in` and `not in`

``` python
message = "Learning Python"
print("Python" in message)    # True
print("Java" not in message)  # True
```

Membership and string comparisons are case-sensitive.

### Comparisons

``` python
print("Python" == "Python")  # True
print("Python" == "python")  # False
```

Ordering comparisons use lexicographical Unicode code-point order, which
is not necessarily the same as natural-language dictionary ordering.

## 7. Common String Methods

String methods are called using dot notation. Methods that transform
text return new strings because strings are immutable.

### 7.1 `split()`

Divides a string into a list of substrings.

Syntax:

``` python
string.split(sep=None, maxsplit=-1)
```

  Argument     Meaning
  ------------ -----------------------------------------------------
  `sep`        Separator; `None` means split on runs of whitespace
  `maxsplit`   Maximum number of splits; `-1` means no limit

Return value: a list of strings.

``` python
sentence = "Python is easy to learn"
print(sentence.split())
# ['Python', 'is', 'easy', 'to', 'learn']

data = "apple,banana,mango"
print(data.split(","))
# ['apple', 'banana', 'mango']

text = "one-two-three-four"
print(text.split("-", 2))
# ['one', 'two', 'three-four']
```

With `sep=None`, repeated whitespace is treated as one separator and
leading/trailing whitespace is ignored. With an explicit separator,
repeated separators can produce empty strings:

``` python
print("a,,b".split(","))
# ['a', '', 'b']
```

An empty separator raises `ValueError`.

### 7.2 `join()`

Combines an iterable of strings, placing the separator between elements.

Syntax:

``` python
separator.join(iterable)
```

-   `separator`: string inserted between elements.
-   `iterable`: iterable containing strings.
-   Return value: a new string.

``` python
words = ["Python", "is", "powerful"]
print(" ".join(words))
# Python is powerful

fruits = ["apple", "banana", "mango"]
print(", ".join(fruits))
# apple, banana, mango
```

Every element must be a string, otherwise `join()` raises `TypeError`.

### 7.3 `strip()`

Removes leading and trailing whitespace, or selected characters, and
returns a new string.

Syntax:

``` python
string.strip(chars=None)
```

-   `chars`: optional characters to remove from both ends.
-   Return value: a new string.

``` python
username = "   vivek   "
print(username.strip())  # vivek
```

Related methods: - `lstrip()` removes from the left. - `rstrip()`
removes from the right.

Important: `chars` is treated as a set of individual characters, not one
exact substring.

``` python
print("www.example.com".strip("w.com"))
```

This removes any listed character from either end until another
character is encountered.

### 7.4 `replace()`

Returns a copy with occurrences of one substring replaced.

Syntax:

``` python
string.replace(old, new, count=-1)
```

  Argument   Meaning
  ---------- --------------------------------------
  `old`      Substring to find
  `new`      Replacement text
  `count`    Maximum replacements; `-1` means all

``` python
message = "I like Java"
print(message.replace("Java", "Python"))

text = "one one one"
print(text.replace("one", "two", 2))  # two two one
```

If `old` is absent, the content remains unchanged.

### 7.5 `find()`

Returns the lowest index where a substring is found, or `-1` if it is
absent.

Syntax:

``` python
string.find(sub, start=0, end=len(string))
```

-   `sub`: substring to search for.
-   `start`: optional starting index.
-   `end`: optional ending boundary, excluded.
-   Return value: integer index or `-1`.

``` python
message = "Learning Python"
print(message.find("Python"))  # 9
print(message.find("Java"))    # -1

text = "banana"
print(text.find("a"))          # 1
print(text.find("a", 2))       # 3
```

`find()` is case-sensitive and returns the first match. Unlike
`index()`, it does not raise `ValueError` when no match is found.

### 7.6 `startswith()`

Checks whether a string begins with a specified prefix.

Syntax:

``` python
string.startswith(prefix, start=0, end=len(string))
```

-   `prefix`: string or tuple of strings to test.
-   `start`, `end`: optional range to check.
-   Return value: `True` or `False`.

``` python
filename = "report.pdf"
print(filename.startswith("report"))  # True
print(filename.startswith(("img", "report")))  # True
```

### 7.7 `endswith()`

Checks whether a string ends with a specified suffix.

Syntax:

``` python
string.endswith(suffix, start=0, end=len(string))
```

-   `suffix`: string or tuple of strings to test.
-   `start`, `end`: optional range to check.
-   Return value: `True` or `False`.

``` python
filename = "report.pdf"
print(filename.endswith(".pdf"))  # True
print(filename.endswith((".jpg", ".jpeg", ".png")))  # False
```

### Method summary

  Method           Purpose                            Return value
  ---------------- ---------------------------------- ---------------
  `split()`        Divide text into parts             List
  `join()`         Combine strings with a separator   String
  `strip()`        Remove characters from both ends   String
  `replace()`      Replace substring occurrences      String
  `find()`         Find first occurrence              Index or `-1`
  `startswith()`   Check prefix                       Boolean
  `endswith()`     Check suffix                       Boolean

## 8. Other Useful String Methods

  -------------------------------------------------------------------------
  Method                  Purpose                 Example
  ----------------------- ----------------------- -------------------------
  `lower()`               Convert to lowercase    `"PYTHON".lower()` →
                                                  `"python"`

  `upper()`               Convert to uppercase    `"python".upper()` →
                                                  `"PYTHON"`

  `capitalize()`          Uppercase first         `"hELLO".capitalize()` →
                          character, lowercase    `"Hello"`
                          rest                    

  `title()`               Convert words to title  `"hello world".title()` →
                          case                    `"Hello World"`

  `swapcase()`            Swap letter case        `"PyThOn".swapcase()` →
                                                  `"pYtHoN"`

  `count(sub)`            Count non-overlapping   `"banana".count("a")` →
                          occurrences             `3`

  `isalpha()`             Check non-empty         `"Python".isalpha()` →
                          alphabetic text         `True`

  `isdigit()`             Check non-empty digit   `"123".isdigit()` →
                          characters              `True`

  `isalnum()`             Check non-empty         `"abc123".isalnum()` →
                          letters/digits          `True`

  `isspace()`             Check non-empty         `"   ".isspace()` →
                          whitespace text         `True`
  -------------------------------------------------------------------------

These methods return new strings or Boolean/integer results; they do not
modify the original. Unicode behavior differs between `isdecimal()`,
`isdigit()`, and `isnumeric()`.

## 9. f-Strings and String Formatting

String formatting inserts values into text in a readable way.

### 9.1 f-Strings

An f-string is prefixed with `f` or `F`. Expressions inside `{}` are
evaluated and their results inserted.

Syntax:

``` python
f"text {expression}"
```

Example:

``` python
name = "Vivek"
age = 21
message = f"My name is {name} and I am {age} years old."
print(message)
```

Expressions can be used:

``` python
a = 10
b = 5
print(f"Sum: {a + b}")
print(f"Product: {a * b}")
```

### Decimal places

``` python
price = 123.45678
print(f"Price: {price:.2f}")  # Price: 123.46
```

`.2f` displays two digits after the decimal point.

### Width and alignment

``` python
name = "Python"
print(f"|{name:<10}|")  # Left aligned
print(f"|{name:>10}|")  # Right aligned
print(f"|{name:^10}|")  # Center aligned
```

### Thousands separators and percentages

``` python
amount = 1234567.89
ratio = 0.8567

print(f"{amount:,.2f}")  # 1,234,567.89
print(f"{ratio:.1%}")    # 85.7%
```

### Zero padding

``` python
number = 7
print(f"{number:03d}")  # 007
```

### Debug-style formatting

``` python
total = 150
print(f"{total=}")  # total=150
```

### Literal braces

Use doubled braces to display braces rather than evaluate an expression:

``` python
print(f"Use {{name}} as a placeholder.")
```

An f-string produces a string. It formats expressions; it does not
execute the contents of a string variable as Python code.

### 9.2 The `str.format()` Method

Syntax:

``` python
"template {}".format(value)
```

Example:

``` python
name = "Vivek"
age = 21

message = "Name: {}, Age: {}".format(name, age)
print(message)
```

Positional indices:

``` python
print("{1} is learning {0}".format("Python", "Vivek"))
```

Named fields:

``` python
print("Name: {name}, Age: {age}".format(name="Vivek", age=21))
```

Decimal formatting:

``` python
price = 123.456
print("Price: {:.2f}".format(price))
```

### f-Strings versus `format()`

  -----------------------------------------------------------------------
  f-Strings                           `str.format()`
  ----------------------------------- -----------------------------------
  Expressions are written directly    Values are supplied to `.format()`
  inside `{}`                         

  Usually concise and readable        Useful for reusable templates

  Available from Python 3.6           Available in older Python versions
                                      too

  `f"Hello {name}"`                   `"Hello {}".format(name)`
  -----------------------------------------------------------------------

For modern Python code, f-strings are usually the clearest choice for
straightforward formatting.

## 10. Normalizing User Input

**Input normalization** transforms user-provided text into a consistent
form before processing or comparison.

For example, `"  VIVEK "`, `"vivek"`, and `"Vivek"` may need to be
treated consistently in a case-insensitive username search.

### Basic normalization

``` python
username = input("Enter username: ")
normalized_username = username.strip().lower()
print(normalized_username)
```

### Normalize repeated whitespace

``` python
full_name = input("Enter your full name: ")
normalized_name = " ".join(full_name.split())
print(normalized_name)
```

This splits on runs of whitespace and joins the words using one ordinary
space.

### Case-insensitive comparison

``` python
answer = input("Continue? ")

if answer.strip().lower() == "yes":
    print("Continuing...")
else:
    print("Stopped.")
```

Important considerations: - Do not remove internal spaces if they are
meaningful. - Do not lowercase passwords; password comparison is
normally case-sensitive. - Normalization rules should match the
application's needs. - `strip()` affects the ends, not the middle. -
`.casefold()` supports more comprehensive Unicode caseless matching than
`.lower()`.

## 11. Practical Program 1: Reverse a String

Objective: accept a string and display it in reverse order.

### Using slicing

``` python
text = input("Enter a string: ")
reversed_text = text[::-1]
print("Reversed string:", reversed_text)
```

Input `Python` produces `nohtyP`.

### Using a loop

``` python
text = input("Enter a string: ")
reversed_text = ""

for character in text:
    reversed_text = character + reversed_text

print("Reversed string:", reversed_text)
```

Test with a word, a sentence, an empty string, and text containing
digits and punctuation.

Note: reversing by code point does not always preserve the visual order
of complex Unicode characters such as some emoji sequences.

## 12. Practical Program 2: Count Vowels

Objective: count the five basic English vowels (`a`, `e`, `i`, `o`,
`u`).

``` python
text = input("Enter a string: ")

vowels = "aeiou"
count = 0

for character in text.lower():
    if character in vowels:
        count += 1

print("Number of vowels:", count)
```

Explanation: 1. Store the vowels in a string. 2. Start the counter at
zero. 3. Convert input to lowercase so uppercase vowels are included. 4.
Visit each character. 5. Use `in` to test whether it is a vowel. 6.
Increase the counter when a vowel is found.

Test with `"Python"`, `"EDUCATION"`, `"Hello World"`, `"rhythm"`, and an
empty string. This exercise counts the five basic English vowels, not
every vowel used in all languages.

## 13. Practical Program 3: Palindrome Checker

A **palindrome** reads the same forwards and backwards under the
comparison rules selected by the program.

Examples: `madam`, `level`, `radar`.

### Basic case-sensitive checker

``` python
text = input("Enter a word: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
```

### Ignore capitalization and whitespace

``` python
text = input("Enter text: ")

normalized_text = "".join(text.lower().split())

if normalized_text == normalized_text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
```

`"Never odd or even"` becomes `"neveroddoreven"` before comparison.

This version ignores whitespace and capitalization but retains
punctuation. To ignore punctuation too, define a normalization rule that
keeps only the characters you want.

  Input                                                    Expected result
  -------------------------------------------------------- ---------------------------------------
  `madam`                                                  Palindrome
  `Level` with normalized comparison                       Palindrome
  `Python`                                                 Not a palindrome
  `Never odd or even` with whitespace/case normalization   Palindrome
  Empty string                                             Palindrome under this comparison rule

An empty string compares equal to its reverse. Whether empty input is
acceptable is a separate application requirement.

## 14. Practical Program 4: Normalize User Input

Objective: remove unnecessary whitespace and create a consistent
lowercase form.

Requirements: 1. Accept text from the user. 2. Remove leading and
trailing whitespace. 3. Convert it to lowercase. 4. Replace repeated
internal whitespace with a single space. 5. Display the original and
normalized forms.

Example implementation:

``` python
user_input = input("Enter your name: ")

cleaned_text = " ".join(user_input.strip().split())
normalized_text = cleaned_text.lower()

print("Original input:", repr(user_input))
print("Cleaned text:", cleaned_text)
print("Normalized text:", normalized_text)
```

For input:

``` text
   VIVEK    NILAPALLE
```

The normalized output is:

``` text
vivek nilapalle
```

`repr()` makes spaces and certain special characters easier to see.
Lowercasing is appropriate for this normalization exercise, but real
applications should preserve names when capitalization matters.

## 15. Common Mistakes

1.  **Confusing indexing and slicing:** `text[2]` accesses one
    character; `text[1:4]` extracts a portion.
2.  **Forgetting zero-based indexing:** the first character is at index
    `0`.
3.  **Including the stop boundary:** `text[0:3]` selects indices 0, 1,
    and 2.
4.  **Invalid direct index:** indexing outside the valid range raises
    `IndexError`; slicing outside boundaries is generally safe.
5.  **Modifying a character directly:** strings are immutable; create a
    new string instead.
6.  **Assuming methods modify the original:** assign the returned value
    if you need to keep it.
7.  **Confusing `find()` and `index()`:** `find()` returns `-1`;
    `index()` raises `ValueError` when absent.
8.  **Misunderstanding `strip()`:** its `chars` argument is a set of
    characters, not an exact substring.
9.  **Passing non-strings to `join()`:** all elements must be strings.
10. **Forgetting case sensitivity:** searches and comparisons are
    case-sensitive by default.
11. **Forgetting `split()` returns a list:** use `join()` to combine
    parts back into a string.
12. **Incorrect f-string braces:** expressions go inside `{}`; use `{{`
    and `}}` for literal braces.
13. **Over-normalizing data:** lowercasing or removing spaces may be
    wrong for passwords, names, and codes.

## 16. Independent Practice Questions --- `practice.py`

Write your own solutions. These are problem statements, not solutions.

### Section A: String Basics and Indexing

1.  Take a string and display its length using `len()`.
2.  Display the first and last characters of a non-empty string.
3.  Display the middle character. Decide how to handle even-length
    strings.
4.  Display all characters using positive indexing.
5.  Display the last three characters using negative slicing.
6.  Extract the first and second halves of a string. Define how to
    handle odd lengths.
7.  Check whether a string contains `"Python"`.
8.  Display every second character.
9.  Create a string containing letters, digits, spaces, and punctuation;
    explore its length and indexing.
10. Demonstrate string immutability and then create a modified copy.

### Section B: Slicing and Reversing

11. Reverse a string using slicing.
12. Reverse a string using a loop without slicing.
13. Extract a substring using user-provided start and stop indices.
14. Display a string backwards while selecting every second character.
15. Check whether the first half matches the reversed second half.
    Define how to handle odd lengths.

### Section C: String Methods

16. Split a sentence into words using `split()`.
17. Join several words using a hyphen.
18. Remove leading and trailing whitespace from input.
19. Replace every space in a sentence with an underscore.
20. Replace only the first two occurrences of a selected word.
21. Find the first occurrence of a substring and report if absent.
22. Check whether a file name starts with `"report"`.
23. Check whether a file name ends with `.pdf`, `.txt`, or `.csv`.
24. Count occurrences of a selected character.
25. Convert a sentence to lowercase, uppercase, and title case.

### Section D: f-Strings and Formatting

26. Take a name and age and display them using an f-string.
27. Take two numbers and display their sum, difference, product, and
    quotient using formatted output.
28. Display a price with exactly two decimal places.
29. Display a number right-aligned in a field of width 10.
30. Display a number with thousands separators.
31. Create a student report containing name, marks, percentage, and
    grade.
32. Recreate a formatted message using `str.format()`.

### Section E: String Problem-Solving

33. Count vowels in a string.
34. Count vowels and consonants separately; define how spaces, digits,
    and punctuation are handled.
35. Check whether a word is a palindrome.
36. Check whether a sentence is a palindrome after ignoring
    capitalization and whitespace.
37. Normalize a name by removing extra whitespace and applying a
    consistent capitalization rule.
38. Count the words in a sentence.
39. Find the longest word in a sentence; decide how to handle
    punctuation and ties.
40. Count uppercase letters, lowercase letters, digits, spaces, and
    special characters.
41. Remove all spaces from a string.
42. Replace repeated spaces with a single space.
43. Check whether a string contains only digits using `isdigit()`.
44. Check whether a string contains only alphabetic characters using
    `isalpha()`.
45. Perform a basic email-like input check for an `@` and a suitable
    domain suffix. This is not complete email validation.

## 17. Interview and Revision Questions

1.  What is a string in Python?
2.  Which data type represents strings?
3.  What is the difference between single, double, and triple quotes?
4.  What are escape characters?
5.  What is a raw string?
6.  What is string indexing?
7.  Why does Python use zero-based indexing?
8.  What is negative indexing?
9.  What is string slicing?
10. What does the stop index mean?
11. What happens when a direct index is out of range?
12. How does indexing differ from slicing?
13. What does string immutability mean?
14. How can you create a modified string?
15. What does `len()` return?
16. What does `split()` return?
17. How do `split()` and `join()` differ?
18. What does `strip()` remove?
19. How does `strip(chars)` interpret its argument?
20. What is the purpose of `count` in `replace()`?
21. What does `find()` return when a substring is absent?
22. How does `find()` differ from `index()`?
23. What do `startswith()` and `endswith()` check?
24. What is an f-string?
25. How do you format a float to two decimal places?
26. How do you display literal curly braces in an f-string?
27. How does an f-string differ from `str.format()`?
28. Why is input normalization useful?
29. Why should passwords generally not be lowercased?
30. How does reversing a string differ from checking whether it is a
    palindrome?

## 18. Quick Revision Summary

  Concept             Key point
  ------------------- ---------------------------------------------
  String              Immutable sequence of Unicode characters
  `str`               Built-in string type
  Positive indexing   Starts at `0`
  Negative indexing   Starts at `-1` from the end
  Slicing             `string[start:stop:step]`; stop is excluded
  Immutability        Characters cannot be changed in place
  `len()`             Returns the number of characters
  `split()`           Splits a string into a list
  `join()`            Joins an iterable of strings
  `strip()`           Removes selected characters from both ends
  `replace()`         Returns a string with replacements
  `find()`            Returns an index or `-1`
  `startswith()`      Checks a prefix
  `endswith()`        Checks a suffix
  f-string            Inserts expressions into formatted text
  `format()`          Inserts values into replacement fields
  Normalization       Converts text into a consistent form

### Key reminders

-   Strings are immutable.
-   Indexing starts at zero; negative indices access from the end.
-   Slicing includes the start and excludes the stop.
-   A negative slicing step can reverse a string.
-   Transforming string methods return new strings.
-   `split()` returns a list; `join()` returns a string.
-   `find()` returns `-1` when no match is found.
-   String searches and comparisons are case-sensitive unless you
    normalize the text.
-   f-strings use braces to evaluate and insert expressions.
-   Normalize input according to the meaning of the data.
