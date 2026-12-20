# Day 25 — Regular Expressions (`re`), `sys` and Environment Variables

## 1. Introduction

Day 25 introduces three useful parts of Python's standard library:

- **`re`** — works with text patterns using regular expressions. It helps validate, search, extract, split, and replace text.
- **`sys`** — provides access to information and functionality related to the Python interpreter and the running program, including command-line arguments and standard input/output streams.
- **Environment variables** — provide configuration to a program from outside its source code. Python accesses them mainly through `os.environ` and `os.getenv()`.

These tools are useful in data processing, automation scripts, log analysis, command-line applications, configuration management, and backend development.

---

# Part A — Regular Expressions with `re`

## 2. What Is a Regular Expression?

A **regular expression (regex)** is a sequence of characters that describes a text pattern.

For example, a pattern can describe:

- A sequence of digits.
- A word beginning with a capital letter.
- An email-like string.
- A date in a particular format.
- Multiple spaces.
- A word that appears at the beginning or end of a line.

Python provides the `re` module for regular-expression operations.

```python
import re

text = "My contact number is 9876543210"
pattern = r"\d{10}"

match = re.search(pattern, text)

if match:
    print(match.group())
```

Output:

```text
9876543210
```

### Why use raw strings for regex patterns?

Regex patterns often contain backslashes, such as `\d`, `\w`, and `\s`.

Use raw strings (`r"..."`) for patterns so Python does not interpret backslashes as ordinary string escape sequences first.

```python
pattern = r"\d+"
```

This is generally clearer and safer than:

```python
pattern = "\\d+"
```

A raw string does not change regex behavior; it changes how Python reads the string literal.

---

## 3. Common Regex Characters and Their Meanings

### 3.1 Character classes and shorthand classes

| Pattern | Meaning | Example matches |
|---|---|---|
| `.` | Any character except newline by default | `a`, `7`, `?` |
| `\d` | A digit | `0`, `5`, `9` |
| `\D` | A non-digit | `A`, `?`, space |
| `\w` | A word character (letters, digits, underscore) | `A`, `7`, `_` |
| `\W` | A non-word character | `!`, `@`, space |
| `\s` | A whitespace character | space, tab, newline |
| `\S` | A non-whitespace character | `A`, `4`, `!` |
| `[abc]` | One character from the listed set | `a`, `b`, or `c` |
| `[a-z]` | One lowercase ASCII letter in the range | `a` to `z` |
| `[A-Z]` | One uppercase ASCII letter in the range | `A` to `Z` |
| `[0-9]` | One digit | `0` to `9` |
| `[^abc]` | One character not in the listed set | `x`, `7`, `!` |

Examples:

```python
import re

print(re.findall(r"\d", "Room 25, Floor 3"))
# ['2', '5', '3']

print(re.findall(r"\w+", "Python is_fun 2026"))
# ['Python', 'is_fun', '2026']

print(re.findall(r"[A-Z]", "PyTHon"))
# ['P', 'T', 'H']
```

**Important:** `\w` and `\d` are Unicode-aware by default in Python's string regex patterns. If you specifically need ASCII-only matching, use the `re.ASCII` flag or explicit ranges such as `[0-9]` and `[A-Za-z]`.

### 3.2 Anchors and boundaries

| Pattern | Meaning |
|---|---|
| `^` | Start of the string; with `re.MULTILINE`, start of each line |
| `$` | End of the string; with `re.MULTILINE`, end of each line |
| `\A` | Absolute start of the string |
| `\Z` | Absolute end of the string |
| `\b` | Word boundary |
| `\B` | Not a word boundary |

Examples:

```python
import re

print(bool(re.search(r"^Python", "Python is useful")))
# True

print(bool(re.search(r"Python$", "I am learning Python")))
# True

print(re.findall(r"\bcat\b", "cat category bobcat cat"))
# ['cat', 'cat']
```

A word boundary is a position between a word character and a non-word character, or at the beginning or end of a string when adjacent to a word character.

### 3.3 Quantifiers

Quantifiers specify how many times the preceding character, group, or character class may occur.

| Quantifier | Meaning |
|---|---|
| `*` | Zero or more |
| `+` | One or more |
| `?` | Zero or one |
| `{n}` | Exactly `n` times |
| `{n,}` | At least `n` times |
| `{n,m}` | Between `n` and `m` times |

Examples:

```python
import re

print(re.findall(r"\d+", "A12 B5 C300"))
# ['12', '5', '300']

print(re.findall(r"\d{4}", "1999 2026 25"))
# ['1999', '2026']

print(re.findall(r"colou?r", "color colour"))
# ['color', 'colour']
```

The `?` in `colou?r` makes the preceding `u` optional.

### 3.4 Greedy and non-greedy quantifiers

Quantifiers are greedy by default: they try to match as much text as possible while still allowing the overall pattern to match.

Adding `?` after a quantifier makes it non-greedy (lazy): it tries to match as little as possible.

```python
import re

text = "<b>First</b><b>Second</b>"

print(re.findall(r"<b>.*</b>", text))
# ['<b>First</b><b>Second</b>']

print(re.findall(r"<b>.*?</b>", text))
# ['<b>First</b>', '<b>Second</b>']
```

Greedy matching can produce surprising results. Use non-greedy matching when the shortest suitable match is intended, but do not assume it replaces proper parsing of complex formats such as HTML.

### 3.5 Alternation and grouping

- `|` means OR.
- `(...)` groups a pattern and normally captures the matched text.
- `(?:...)` groups a pattern without capturing it.

```python
import re

text = "I use Python and Java"

print(re.findall(r"Python|Java", text))
# ['Python', 'Java']

print(re.findall(r"(cat|dog)s?", "cat dogs cats"))
# ['cat', 'dog', 'cat']
```

Groups are useful for applying quantifiers to a sequence:

```python
pattern = r"(ab)+"

print(re.findall(pattern, "ab abab abc"))
# ['ab', 'ab']
```

Because the pattern contains a capturing group, `findall()` returns the captured group rather than the full match. Use a non-capturing group if you want the full matched text:

```python
print(re.findall(r"(?:ab)+", "ab abab abc"))
# ['ab', 'abab']
```

---

## 4. Main Functions in the `re` Module

### 4.1 `re.search(pattern, string, flags=0)`

Searches the string for the **first location** where the pattern matches.

Returns a match object if a match is found; otherwise returns `None`.

```python
import re

text = "Order number: 45821"

match = re.search(r"\d+", text)

if match:
    print(match.group())
    print(match.start())
    print(match.end())
```

Output:

```text
45821
15
20
```

Use `search()` when the pattern may appear anywhere in the string.

### 4.2 `re.match(pattern, string, flags=0)`

Checks for a match only at the **beginning** of the string.

```python
import re

print(re.match(r"Python", "Python is easy"))
# Match object

print(re.match(r"easy", "Python is easy"))
# None
```

`match()` does not search the entire string. For a match at the beginning of each line, use `re.search()` with `re.MULTILINE` and an appropriate `^` anchor, or process lines individually.

### 4.3 `re.fullmatch(pattern, string, flags=0)`

Checks whether the **entire string** matches the pattern.

```python
import re

print(bool(re.fullmatch(r"\d{10}", "9876543210")))
# True

print(bool(re.fullmatch(r"\d{10}", "Number: 9876543210")))
# False
```

Use `fullmatch()` for format validation when the entire input must follow the pattern.

### 4.4 `re.findall(pattern, string, flags=0)`

Returns all non-overlapping matches as a list.

```python
import re

text = "Marks: 78, 85, 91"

numbers = re.findall(r"\d+", text)
print(numbers)
# ['78', '85', '91']
```

If the pattern has capturing groups, the result shape changes:

- No capturing groups: list of complete matched strings.
- One capturing group: list of captured strings.
- Multiple capturing groups: list of tuples containing captured strings.

### 4.5 `re.finditer(pattern, string, flags=0)`

Returns an iterator that yields match objects for all non-overlapping matches.

```python
import re

text = "A12 B345 C6"

for match in re.finditer(r"\d+", text):
    print(match.group(), match.start(), match.end())
```

Use `finditer()` when you need match positions or want to process matches one at a time.

### 4.6 `re.split(pattern, string, maxsplit=0, flags=0)`

Splits a string wherever the pattern matches.

```python
import re

text = "apple,banana;orange mango"

items = re.split(r"[,;\s]+", text)
print(items)
# ['apple', 'banana', 'orange', 'mango']
```

Parameters:

- `pattern`: delimiter pattern.
- `string`: input text.
- `maxsplit`: maximum number of splits; `0` means no limit.
- `flags`: optional regex flags.

If a capturing group is used in the separator pattern, captured separators are included in the output list.

### 4.7 `re.sub(pattern, repl, string, count=0, flags=0)`

Replaces matches with a replacement string or the result of a replacement function.

```python
import re

text = "My phone is 9876543210"

masked = re.sub(r"\d(?=\d{4})", "*", text)
print(masked)
# My phone is ******3210
```

Parameters:

- `pattern`: pattern to find.
- `repl`: replacement string or callable.
- `string`: original string.
- `count`: maximum number of replacements; `0` means replace all.
- `flags`: optional regex flags.

Backreferences can be used in replacement strings:

```python
text = "2026-12-08"
result = re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", text)
print(result)
# 08/12/2026
```

A callable replacement is useful when the replacement depends on the matched value:

```python
import re

text = "Price: 100, Tax: 18"

def double_number(match):
    return str(int(match.group()) * 2)

print(re.sub(r"\d+", double_number, text))
# Price: 200, Tax: 36
```

### 4.8 `re.escape(pattern)`

Escapes regex-special characters so a string can be searched as a literal pattern.

```python
import re

user_text = "price is $25.00"

pattern = re.escape("$25.00")
print(re.search(pattern, user_text).group())
# $25.00
```

This is especially useful when part of a regex pattern comes from user-provided literal text.

### 4.9 `re.compile(pattern, flags=0)`

Compiles a pattern into a reusable regex pattern object.

```python
import re

number_pattern = re.compile(r"\d+")

print(number_pattern.findall("A12 B45 C9"))
# ['12', '45', '9']

match = number_pattern.search("Order 789")
if match:
    print(match.group())
```

Useful pattern-object methods include:

- `search(string)`
- `match(string)`
- `fullmatch(string)`
- `findall(string)`
- `finditer(string)`
- `split(string, maxsplit=0)`
- `sub(repl, string, count=0)`

Compile a pattern when you reuse it or want to make the pattern a named part of your program. For a one-off pattern, module-level functions are often simpler.

---

## 5. Match Objects

Functions such as `search()`, `match()`, `fullmatch()`, and `finditer()` can return match objects.

Important match-object methods and attributes:

| Method / attribute | Meaning |
|---|---|
| `group()` | Returns the complete match |
| `group(1)` | Returns the first captured group |
| `groups()` | Returns a tuple of captured groups |
| `groupdict()` | Returns named captured groups as a dictionary |
| `start()` | Start index of the match |
| `end()` | End index (exclusive) |
| `span()` | Tuple containing start and end indices |
| `string` | Original searched string |
| `re` | Compiled pattern used for the match |

Example:

```python
import re

pattern = r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"
text = "Date: 2026-12-08"

match = re.search(pattern, text)

if match:
    print(match.group())
    print(match.group("year"))
    print(match.groupdict())
    print(match.span())
```

Output:

```text
2026-12-08
2026
{'year': '2026', 'month': '12', 'day': '08'}
(6, 16)
```

### Named capturing groups

Syntax:

```python
(?P<name>pattern)
```

Example:

```python
pattern = r"(?P<username>\w+)@(?P<domain>[\w.-]+)"
```

Named groups make complex patterns easier to understand and maintain.

### Non-capturing groups

Syntax:

```python
(?:pattern)
```

Use them when grouping is needed for alternation or quantification but you do not need to retrieve the group separately.

---

## 6. Regex Flags

Flags modify how a regular expression behaves.

| Flag | Meaning |
|---|---|
| `re.IGNORECASE` or `re.I` | Case-insensitive matching |
| `re.MULTILINE` or `re.M` | `^` and `$` match line boundaries as well as string boundaries |
| `re.DOTALL` or `re.S` | Makes `.` match newline characters too |
| `re.ASCII` or `re.A` | Makes certain character classes use ASCII-only behavior |
| `re.VERBOSE` or `re.X` | Allows whitespace and comments in a pattern for readability |

Examples:

```python
import re

# Case-insensitive
print(re.findall(r"python", "Python PYTHON python", re.IGNORECASE))

# Match the beginning of each line
text = "Python\nJava\nPython"
print(re.findall(r"^Python", text, re.MULTILINE))

# Dot matches newlines
text = "Start\nMiddle\nEnd"
print(bool(re.search(r"Start.*End", text, re.DOTALL)))
```

### Readable patterns with `re.VERBOSE`

```python
import re

date_pattern = re.compile(
    r"""
    (?P<year>\d{4})   # Four-digit year
    -                 # Hyphen
    (?P<month>\d{2})  # Two-digit month
    -                 # Hyphen
    (?P<day>\d{2})    # Two-digit day
    """,
    re.VERBOSE
)

print(date_pattern.fullmatch("2026-12-08").groupdict())
```

In verbose mode, unescaped whitespace outside character classes is ignored and `#` starts a comment. If you need a literal space or `#`, escape it or place it in a suitable character class.

---

## 7. Backreferences and Lookarounds

These are more advanced regex features. Learn their purpose and basic syntax before trying to write complicated patterns.

### 7.1 Backreferences

A backreference matches the same text that an earlier capturing group matched.

```python
import re

text = "hello hello world"

match = re.search(r"\b(\w+)\s+\1\b", text)

if match:
    print(match.group())
# hello hello
```

Here, `\1` refers to the text captured by the first group.

Named backreference syntax:

```python
pattern = r"(?P<word>\w+)\s+(?P=word)"
```

### 7.2 Lookahead assertions

A lookahead checks what comes after the current position without consuming that text as part of the match.

- `(?=...)` — positive lookahead: the following text must match.
- `(?!...)` — negative lookahead: the following text must not match.

Example: find numbers followed by `kg`.

```python
import re

text = "5kg 10m 20kg"
print(re.findall(r"\d+(?=kg)", text))
# ['5', '20']
```

### 7.3 Lookbehind assertions

A lookbehind checks what appears before the current position.

- `(?<=...)` — positive lookbehind.
- `(?<!...)` — negative lookbehind.

```python
import re

text = "₹500 $300 ₹700"

print(re.findall(r"(?<=₹)\d+", text))
# ['500', '700']
```

Python's standard `re` module requires lookbehind patterns to have fixed length. Variable-length lookbehind is not supported.

### 7.4 When to use advanced features

Use groups, named groups, and lookarounds when they make a pattern clearer. Avoid writing a single enormous regex for a task that would be easier to understand with a few smaller steps or ordinary Python code.

---

## 8. Practical Regex Examples

### Example 1: Extract all numbers

```python
import re

text = "There are 12 apples, 8 bananas and 25 oranges."

numbers = re.findall(r"\d+", text)
print(numbers)
```

Output:

```text
['12', '8', '25']
```

### Example 2: Find words beginning with a capital letter

```python
import re

text = "Python is Popular and Java is Powerful."

words = re.findall(r"\b[A-Z][a-zA-Z]*\b", text)
print(words)
```

### Example 3: Basic email-like format check

```python
import re

email = input("Enter email: ").strip()

pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

if re.fullmatch(pattern, email):
    print("The input matches the basic email pattern.")
else:
    print("The input does not match the basic email pattern.")
```

This is only a basic format check. It does not prove that the address exists, can receive messages, or follows every rule of the full email-address standard.

### Example 4: Validate a ten-digit number

```python
import re

number = input("Enter a 10-digit number: ").strip()

if re.fullmatch(r"[0-9]{10}", number):
    print("Valid format")
else:
    print("Invalid format")
```

Use `[0-9]` when the requirement explicitly means ASCII digits `0` through `9`.

### Example 5: Normalize repeated whitespace

```python
import re

text = "Python    is\n\nvery\tuseful"

cleaned = re.sub(r"\s+", " ", text).strip()
print(cleaned)
# Python is very useful
```

### Example 6: Extract dates in a specific format

```python
import re

text = "Events: 2026-01-15, 2026-12-08 and 08/12/2026"

dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)
print(dates)
```

The regex checks the shape of the date, not whether the calendar date is valid. For actual calendar validation, parse the result with `datetime.strptime()` and handle invalid dates.

### Example 7: Mask all but the last four digits

```python
import re

number = "9876543210"

masked = re.sub(r"\d(?=\d{4})", "*", number)
print(masked)
# ******3210
```

This example is for demonstrating lookahead and replacement. Real sensitive-data handling should also consider where the original value is stored and logged.

---

## 9. Common Regex Mistakes and Best Practices

1. **Using `match()` when you need to search anywhere.** `match()` checks only the beginning; use `search()` for an occurrence anywhere.
2. **Using `search()` when the entire input must be valid.** Use `fullmatch()` for whole-input validation.
3. **Forgetting raw strings.** Prefer `r"\d+"` for patterns containing backslashes.
4. **Making patterns unnecessarily complicated.** Break a task into smaller patterns or ordinary Python operations.
5. **Confusing greedy and non-greedy matching.** Test patterns against strings containing multiple possible matches.
6. **Ignoring capturing-group effects on `findall()`.** Capturing groups change the structure of its return value.
7. **Assuming a regex proves real-world validity.** A pattern can validate a format, not necessarily the existence or correctness of the underlying information.
8. **Forgetting Unicode behavior.** `\d`, `\w`, and related classes are Unicode-aware by default.
9. **Building patterns unsafely from literal user input.** Use `re.escape()` for text that should be treated literally.
10. **Using regex to parse complex structured languages.** Use a dedicated parser for HTML, JSON, XML, and other structured formats.

---

# Part B — The `sys` Module

## 10. What Is the `sys` Module?

The `sys` module provides access to variables and functions used by the Python interpreter.

It is useful for:

- Reading command-line arguments.
- Accessing interpreter information.
- Working with standard input and output streams.
- Inspecting module search paths.
- Exiting a program with a status code.
- Reading runtime configuration and platform information.

Import it with:

```python
import sys
```

---

## 11. Important `sys` Attributes

### 11.1 `sys.version`

Returns a string describing the Python interpreter version.

```python
import sys

print(sys.version)
```

Example output (the exact version depends on the installed interpreter):

```text
3.x.x (...)
```

### 11.2 `sys.version_info`

Provides structured version information.

```python
import sys

print(sys.version_info)
print(sys.version_info.major)
print(sys.version_info.minor)
print(sys.version_info.micro)
```

Version checking:

```python
import sys

if sys.version_info >= (3, 10):
    print("Python 3.10 or newer")
else:
    print("An older Python version")
```

Prefer `sys.version_info` for programmatic version comparisons instead of comparing version strings.

### 11.3 `sys.platform`

Identifies the platform on which the Python interpreter is running.

```python
import sys

print(sys.platform)
```

Common values include:

- `"win32"` on Windows.
- `"linux"` on Linux.
- `"darwin"` on macOS.

Do not assume every operating system has only one possible platform identifier. For more detailed operating-system information, the `platform` module may be useful.

### 11.4 `sys.executable`

Provides the path to the Python interpreter executable currently running the program.

```python
import sys

print(sys.executable)
```

This is useful when checking which Python installation or virtual environment is executing a script.

### 11.5 `sys.path`

A list of locations Python searches when importing modules.

```python
import sys

for path in sys.path:
    print(path)
```

Python uses this search path to locate modules and packages. The current script's directory and installed package locations are commonly represented in it.

You can temporarily add a directory:

```python
import sys

sys.path.append("D:/my_python_modules")
```

Use this carefully. For a reusable project, proper package structure and installation are generally better than manually modifying `sys.path`.

### 11.6 `sys.modules`

A dictionary of modules that have been loaded in the current Python process.

```python
import sys
import math

print("math" in sys.modules)
print(sys.modules["math"])
```

Python maintains this cache so imported modules can be reused within the process.

---

## 12. Command-Line Arguments with `sys.argv`

Command-line arguments allow a user to provide input when starting a program.

`sys.argv` is a list of strings:

- `sys.argv[0]` is normally the script name or path.
- `sys.argv[1]` is the first argument.
- `sys.argv[2]` is the second argument, and so on.

Example file: `greet.py`

```python
import sys

print(sys.argv)
```

Run from a terminal:

```powershell
python greet.py Vivek
```

Example output:

```text
['greet.py', 'Vivek']
```

The exact value of `sys.argv[0]` can depend on how the program is launched.

### Example: Greeting program

```python
import sys

if len(sys.argv) < 2:
    print("Usage: python greet.py <name>")
    sys.exit(1)

name = sys.argv[1]
print(f"Hello, {name}!")
```

Run:

```powershell
python greet.py Vivek
```

### Example: Add two numbers from command line

```python
import sys

if len(sys.argv) != 3:
    print("Usage: python add.py <number1> <number2>")
    sys.exit(1)

try:
    first = float(sys.argv[1])
    second = float(sys.argv[2])
except ValueError:
    print("Please provide valid numbers.")
    sys.exit(1)

print("Sum:", first + second)
```

Run:

```powershell
python add.py 10 20
```

Output:

```text
Sum: 30.0
```

**Important:** All command-line arguments in `sys.argv` are strings. Convert them to the required type before performing numeric operations.

For larger command-line programs with named options, defaults, help messages, and validation, Python's `argparse` module is usually a better choice. It is part of the standard library.

---

## 13. Exiting a Program with `sys.exit()`

`sys.exit([arg])` raises the `SystemExit` exception. In ordinary command-line execution, this requests that the interpreter terminate.

- `sys.exit()` or `sys.exit(0)` normally indicates successful termination.
- A non-zero integer normally indicates an error.
- A string argument is printed to standard error and indicates an error status.

```python
import sys

age = 15

if age < 18:
    sys.exit("Access denied: age requirement not met.")

print("Access granted")
```

Use exit codes consistently in command-line tools. A caller or automation script can inspect the exit status.

Do not use `sys.exit()` as a substitute for ordinary function returns inside reusable library functions. Prefer returning a result or raising an appropriate exception.

---

## 14. Standard Input, Output and Error Streams

The `sys` module exposes three important streams:

| Stream | Purpose |
|---|---|
| `sys.stdin` | Standard input |
| `sys.stdout` | Standard output |
| `sys.stderr` | Standard error |

### 14.1 `sys.stdout`

Normally used for regular program output.

```python
import sys

sys.stdout.write("Hello from stdout\n")
```

`write()` does not automatically add a newline.

### 14.2 `sys.stderr`

Used for error messages and diagnostics.

```python
import sys

sys.stderr.write("Error: something went wrong\n")
```

Separating regular output from error messages is useful when redirecting output in terminal workflows.

### 14.3 `sys.stdin`

Provides access to standard input.

```python
import sys

print("Enter text (send EOF to finish):")

text = sys.stdin.read()
print("You entered:")
print(text)
```

`sys.stdin.read()` reads until the input stream reaches EOF. In an interactive terminal, EOF is typically signalled with Ctrl+Z then Enter on Windows, or Ctrl+D on Unix-like systems.

For simple interactive input, the built-in `input()` function is usually more convenient.

---

## 15. Other Useful `sys` Features

### `sys.getsizeof(object)`

Returns the approximate size of an object in bytes, not necessarily the total memory used by everything it references.

```python
import sys

numbers = [1, 2, 3, 4, 5]

print(sys.getsizeof(numbers))
```

The result depends on the Python implementation and environment. For a container, the returned size generally does not include the full memory footprint of all contained objects.

### `sys.maxsize`

An integer representing the largest value a Python sequence length can typically have on the current platform. It is often related to the platform's pointer size.

```python
import sys

print(sys.maxsize)
```

Do not confuse this with the largest integer Python can represent. Python integers can grow beyond this value, subject to available memory.

### `sys.getrecursionlimit()` and `sys.setrecursionlimit()`

Read and set the interpreter's recursion limit.

```python
import sys

print(sys.getrecursionlimit())
```

Changing the limit:

```python
import sys

sys.setrecursionlimit(1500)
```

Use this cautiously. Setting an excessively high recursion limit can cause a crash due to stack limitations. Prefer iterative solutions when recursion depth may become large.

### `sys.getdefaultencoding()`

Returns the default string encoding used internally by Python.

```python
import sys

print(sys.getdefaultencoding())
```

This is commonly `"utf-8"` in modern Python 3. It is not a replacement for explicitly choosing an encoding when reading or writing files.

### `sys.getfilesystemencoding()`

Returns the encoding used by Python for converting filesystem names to and from strings.

```python
import sys

print(sys.getfilesystemencoding())
```

---

# Part C — Environment Variables

## 16. What Are Environment Variables?

Environment variables are named values maintained by the operating system or the process environment. Programs can read them to obtain configuration without hardcoding every setting in source code.

Examples of configuration that may be stored in environment variables:

- Application environment (`development`, `testing`, `production`).
- Database host and database name.
- API keys and access tokens.
- Debug-mode setting.
- File paths and service URLs.
- Port numbers.

Example environment variable:

```text
APP_ENV=development
```

Python commonly accesses environment variables through the `os` module.

```python
import os
```

### Why use environment variables?

Consider a program that connects to a database. Hardcoding a password in source code is risky and makes it difficult to use different settings on different computers.

Instead, the program can read configuration from the environment:

```python
import os

database_password = os.getenv("DB_PASSWORD")
```

The source code does not need to contain the actual password.

Environment variables are configuration inputs, not a complete secrets-management system. Avoid printing secrets, committing them to source control, or exposing them in logs.

---

## 17. Reading Environment Variables

### 17.1 `os.getenv(key, default=None)`

Returns the value of an environment variable. If it does not exist, returns the provided default (or `None` if no default is provided).

```python
import os

username = os.getenv("USERNAME")
print(username)
```

With a default:

```python
import os

app_env = os.getenv("APP_ENV", "development")
print(app_env)
```

This is useful when a setting is optional.

### 17.2 `os.environ`

`os.environ` is a mapping representing the current process environment.

```python
import os

print(os.environ.get("PATH"))
```

You can inspect a specific variable:

```python
import os

for key in ("APP_ENV", "DB_HOST", "DB_NAME"):
    print(key, os.environ.get(key))
```

Avoid printing all environment variables in production or shared logs. They may contain credentials or other sensitive configuration.

### 17.3 Difference between `os.getenv()` and `os.environ[]`

```python
import os

# Returns None (or a supplied default) if missing
value = os.getenv("APP_MODE")

# Raises KeyError if missing
value = os.environ["APP_MODE"]
```

Use `getenv()` or `os.environ.get()` when a missing value is acceptable. Use `os.environ["NAME"]` when the setting is required and a missing value should cause an error.

---

## 18. Setting and Removing Environment Variables

### 18.1 Set a variable

```python
import os

os.environ["APP_ENV"] = "development"

print(os.getenv("APP_ENV"))
```

Environment variable values are strings. Convert them when your application needs a number or boolean.

```python
import os

port = int(os.getenv("APP_PORT", "8000"))
debug = os.getenv("DEBUG", "false").lower() == "true"
```

For boolean settings, define the accepted values clearly. The example above treats only `"true"` (ignoring case) as true; values such as `"1"` or `"yes"` are false under that simple rule.

### 18.2 Remove a variable

```python
import os

os.environ.pop("APP_ENV", None)
```

Or:

```python
import os

if "APP_ENV" in os.environ:
    del os.environ["APP_ENV"]
```

### Important behavior

Changes made through `os.environ` affect the current Python process and, where applicable, its subsequently created child processes. They do not permanently change the operating system's user-level or system-level environment settings.

To configure variables for future terminal sessions, use the appropriate operating-system mechanism.

---

## 19. Setting Environment Variables on Windows

### PowerShell — current terminal session

```powershell
$env:APP_ENV = "development"
$env:APP_PORT = "8000"
python app.py
```

Remove a variable from the current PowerShell session:

```powershell
Remove-Item Env:APP_ENV
```

### Command Prompt — current terminal session

```cmd
set APP_ENV=development
set APP_PORT=8000
python app.py
```

Remove a variable:

```cmd
set APP_ENV=
```

### Windows persistent user variable

PowerShell can set a variable for the current Windows user:

```powershell
[Environment]::SetEnvironmentVariable(
    "APP_ENV",
    "production",
    "User"
)
```

A newly opened terminal or process can read the updated user-level value. Existing processes generally keep the environment they inherited when they started.

To remove the persistent user variable:

```powershell
[Environment]::SetEnvironmentVariable(
    "APP_ENV",
    $null,
    "User"
)
```

Use persistent settings thoughtfully. For project-specific configuration, a project-local environment file or a dedicated configuration mechanism may be easier to manage.

---

## 20. Environment Variables on Linux and macOS

Set a variable for the current shell session:

```bash
export APP_ENV=development
export APP_PORT=8000
python app.py
```

Remove it:

```bash
unset APP_ENV
```

A variable set this way is normally available to child processes launched from that shell. To make a variable available in future terminal sessions, add the appropriate export command to the relevant shell startup configuration file, such as `~/.bashrc` or `~/.zshrc`, depending on the shell and session type.

---

## 21. Using a `.env` File

A `.env` file is a plain-text configuration file commonly used by development tools and applications.

Example `.env` file:

```text
APP_ENV=development
APP_PORT=8000
DB_HOST=localhost
DB_NAME=student_db
DEBUG=true
```

Python's standard library does **not** automatically load `.env` files into `os.environ`.

A commonly used third-party package is `python-dotenv`.

Install it:

```powershell
python -m pip install python-dotenv
```

Example:

```python
from dotenv import load_dotenv
import os

load_dotenv()

app_env = os.getenv("APP_ENV", "development")
port = int(os.getenv("APP_PORT", "8000"))

print(app_env)
print(port)
```

A `.env` file should normally be excluded from Git if it contains credentials or private configuration.

Example `.gitignore` entries:

```gitignore
.env
.env.*
!.env.example
```

An `.env.example` file can document the variable names a project requires, using placeholder values rather than real secrets.

Example `.env.example`:

```text
APP_ENV=development
APP_PORT=8000
DB_HOST=localhost
DB_NAME=your_database_name
DB_PASSWORD=replace_with_your_password
```

Never commit actual API keys, passwords, access tokens, or private credentials. If a secret is accidentally committed, deleting it from the latest file is not always enough; it may remain in Git history. Rotate or revoke the exposed secret.

---

## 22. Building a Configuration Module

A project can centralize configuration so that different modules do not repeatedly read and convert environment variables.

Example project structure:

```text
my_project/
│
├── app.py
├── config.py
└── .env
```

`config.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

APP_ENV = os.getenv("APP_ENV", "development")
APP_PORT = int(os.getenv("APP_PORT", "8000"))
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "application_db")
```

`app.py`:

```python
import config

print("Environment:", config.APP_ENV)
print("Port:", config.APP_PORT)
print("Debug:", config.DEBUG)
print("Database host:", config.DB_HOST)
```

For required values, validate them during application startup:

```python
import os

db_password = os.getenv("DB_PASSWORD")

if not db_password:
    raise RuntimeError("Required environment variable DB_PASSWORD is missing.")
```

Do not include the secret's value in the error message.

---

## 23. Security and Configuration Best Practices

1. Do not hardcode passwords, API keys, or tokens in source code.
2. Do not commit real `.env` files containing secrets.
3. Add suitable environment files to `.gitignore`.
4. Provide an `.env.example` containing names and safe placeholders.
5. Do not print or log secret values.
6. Validate required variables when the application starts.
7. Convert strings to integers, booleans, or other required types carefully.
8. Use safe defaults only for settings where a default is genuinely appropriate.
9. Remember that environment variables are inherited by child processes unless the process environment is changed.
10. Use a proper secrets manager for production systems with stronger secret-management requirements.

---

# Part D — Combining `re`, `sys`, and Environment Variables

## 24. Practical Example: Command-Line Contact Validator

This example combines all three topics:

- `sys.argv` reads a contact value from the command line.
- `re.fullmatch()` validates its format.
- `os.getenv()` reads a configurable application mode.

Save as `contact_validator.py`:

```python
import os
import re
import sys

APP_ENV = os.getenv("APP_ENV", "development")

PHONE_PATTERN = re.compile(r"[0-9]{10}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python contact_validator.py <phone_number>")
        return 1

    phone = sys.argv[1]

    if PHONE_PATTERN.fullmatch(phone):
        print("Valid phone number format.")
    else:
        print("Invalid phone number format.")
        return 1

    print(f"Application environment: {APP_ENV}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Run in PowerShell:

```powershell
$env:APP_ENV = "development"
python contact_validator.py 9876543210
```

Possible output:

```text
Valid phone number format.
Application environment: development
```

This program checks only whether the input contains exactly ten ASCII digits. It does not verify whether the number is assigned, active, or reachable.

---

## 25. Practical Example: Log File Analyzer

This example uses regex to extract log levels and `sys.argv` to accept a filename.

Example log file:

```text
2026-12-08 09:00:00 INFO Application started
2026-12-08 09:01:12 WARNING Disk space is low
2026-12-08 09:02:45 ERROR Database connection failed
2026-12-08 09:03:10 INFO Retry completed
```

Program: `log_analyzer.py`

```python
import re
import sys
from pathlib import Path

LOG_PATTERN = re.compile(
    r"^\d{4}-\d{2}-\d{2}\s+"
    r"\d{2}:\d{2}:\d{2}\s+"
    r"(?P<level>INFO|WARNING|ERROR)\s+"
    r"(?P<message>.*)$"
)


def analyze_log(file_path):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}

    with Path(file_path).open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            match = LOG_PATTERN.fullmatch(line.rstrip("\n"))

            if not match:
                continue

            level = match.group("level")
            counts[level] += 1

            print(f"Line {line_number}: {level} - {match.group('message')}")

    return counts


def main():
    if len(sys.argv) != 2:
        print("Usage: python log_analyzer.py <log_file>")
        return 1

    try:
        counts = analyze_log(sys.argv[1])
    except FileNotFoundError:
        print("Error: log file not found.")
        return 1
    except PermissionError:
        print("Error: permission denied.")
        return 1

    print("\nSummary")
    for level, count in counts.items():
        print(f"{level}: {count}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

The pattern is designed for the example log format. Real log formats may contain additional levels, timestamps, multiline messages, or different layouts, so adapt the pattern to the actual format.

---

# Part E — Quick Reference

## 26. Regex Quick Reference

| Need | Pattern / function |
|---|---|
| One digit | `\d` |
| One or more digits | `\d+` |
| One or more word characters | `\w+` |
| One or more whitespace characters | `\s+` |
| Start of string | `^` or `\A` |
| End of string | `$` or `\Z` |
| Exact number of characters | `{n}` |
| Optional character | `?` |
| Either pattern A or B | `A|B` |
| Search anywhere | `re.search()` |
| Match at beginning | `re.match()` |
| Match entire string | `re.fullmatch()` |
| Find all matches | `re.findall()` |
| Iterate over match objects | `re.finditer()` |
| Split by a pattern | `re.split()` |
| Replace matches | `re.sub()` |
| Reuse a compiled pattern | `re.compile()` |

## 27. `sys` Quick Reference

| Attribute / function | Purpose |
|---|---|
| `sys.argv` | Command-line arguments |
| `sys.version` | Interpreter version string |
| `sys.version_info` | Structured version information |
| `sys.platform` | Platform identifier |
| `sys.executable` | Running Python executable path |
| `sys.path` | Module search path |
| `sys.modules` | Loaded module cache |
| `sys.exit()` | Request program termination |
| `sys.stdin` | Standard input stream |
| `sys.stdout` | Standard output stream |
| `sys.stderr` | Standard error stream |
| `sys.getsizeof()` | Approximate size of an object |
| `sys.maxsize` | Typical maximum sequence length value |
| `sys.getrecursionlimit()` | Current recursion limit |
| `sys.setrecursionlimit()` | Change recursion limit |
| `sys.getdefaultencoding()` | Default internal string encoding |

## 28. Environment Variable Quick Reference

| Operation | Code |
|---|---|
| Read with `None` if missing | `os.getenv("NAME")` |
| Read with default | `os.getenv("NAME", "default")` |
| Read required variable | `os.environ["NAME"]` |
| Check existence | `"NAME" in os.environ` |
| Set for current process | `os.environ["NAME"] = "value"` |
| Remove if present | `os.environ.pop("NAME", None)` |
| Load `.env` with third-party package | `load_dotenv()` |

---

# Part F — Common Mistakes Across Day 25

1. Forgetting that `sys.argv` contains strings.
2. Accessing `sys.argv[1]` without checking the number of arguments.
3. Using `re.match()` when the pattern can occur anywhere.
4. Using `re.search()` instead of `re.fullmatch()` for whole-input validation.
5. Forgetting that capturing groups change `findall()` results.
6. Assuming a regex format check proves that an email address or phone number is real.
7. Forgetting that environment variables are strings.
8. Assuming `os.environ` changes permanently modify Windows or Linux settings.
9. Committing `.env` files containing secrets.
10. Printing environment variables or credentials into logs.
11. Using a default for a required configuration value and allowing the application to start incorrectly.
12. Changing `sys.path` unnecessarily instead of structuring a project as a package.
13. Using `sys.exit()` inside ordinary reusable functions instead of returning values or raising exceptions.
14. Raising the recursion limit without understanding the risk.

---

# Part G — Practical Tasks

Complete these tasks in your `practice.py` file. Organize the code using separate functions where appropriate.

## Task 1: Text Pattern Extractor

Create a program that accepts a paragraph and extracts:

- All integer numbers.
- All words beginning with an uppercase letter.
- All email-like strings.
- All words containing at least eight characters.

Use `re.findall()` and explain the purpose of each pattern in comments.

## Task 2: Input Format Validator

Create a menu-driven validator for:

- A ten-digit numeric contact value.
- A basic email-like format.
- A date written as `YYYY-MM-DD`.
- A username containing only letters, digits, and underscores, with a length between 5 and 15 characters.

Use `re.fullmatch()`. For the date, also check whether it is a real calendar date using `datetime`.

## Task 3: Text Cleaner

Accept a paragraph and:

- Remove leading and trailing whitespace.
- Replace repeated whitespace with a single space.
- Replace multiple exclamation marks with one.
- Remove selected punctuation characters.
- Display the cleaned result.

Use `re.sub()` and `re`.

## Task 4: Command-Line Calculator

Create a program that accepts two numbers and an operation from command-line arguments.

Example:

```powershell
python calculator.py 10 5 add
```

Support `add`, `subtract`, `multiply`, and `divide`. Validate argument count and numeric values. Handle division by zero and use meaningful exit codes.

## Task 5: Environment-Based Application Settings

Create a program that reads:

- `APP_NAME`
- `APP_ENV`
- `APP_PORT`
- `DEBUG`

Provide sensible defaults for optional settings. Convert the port to an integer and parse the debug setting explicitly. Display a configuration summary without printing any secret values.

## Task 6: File Search Utility

Accept a filename and a search term through command-line arguments. Read the file and display every line containing the search term, along with its line number.

Extend it to support a regex search option. Handle missing files and invalid regex patterns.

## Task 7: Log Analyzer

Read a log file and count occurrences of `INFO`, `WARNING`, and `ERROR`. Display matching messages and a final summary. Use a compiled regex and `finditer()` or line-by-line matching.

## Task 8: Secret Configuration Checker

Create a configuration checker that expects `DB_HOST`, `DB_NAME`, and `DB_PASSWORD`.

- Report which required variables are missing.
- Do not print their values.
- Do not use real credentials in your practice file.
- Exit with a non-zero status if required settings are missing.

## Task 9: Duplicate Word Detector

Accept a sentence and find words that appear more than once, ignoring case.

Example:

```text
Python is easy and Python is powerful
```

Expected duplicate words include `python` and `is`.

Use `re.findall()` and a dictionary or `collections.Counter`.

## Task 10: Mini Command-Line Text Inspector

Build a command-line program that accepts a text file and reports:

- Total number of lines.
- Total number of words.
- Total number of numeric sequences.
- Total number of email-like strings.
- The five most frequent words (ignore case and basic punctuation).

Use `sys.argv`, `pathlib`, `re`, and `collections.Counter`. Handle missing arguments and file errors.

---

# Part H — Independent Practice Questions

Try these without looking up solutions first. Use functions where appropriate and add test cases.

## A. Regular Expressions

1. Extract all digit sequences from a sentence.
2. Extract all words containing only lowercase letters.
3. Find every word that begins with a vowel.
4. Find words that end with `ing`.
5. Extract all four-digit years from a paragraph.
6. Find all occurrences of a word without matching it as part of a larger word.
7. Replace every sequence of whitespace with one space.
8. Remove all digits from a string.
9. Replace every occurrence of `Python` with `PYTHON`, ignoring case.
10. Split a string using commas, semicolons, or whitespace as delimiters.
11. Validate a username of 5–15 characters using letters, digits, and underscores.
12. Validate a string containing exactly six digits.
13. Extract email-like strings from a block of text.
14. Extract dates in `DD-MM-YYYY` format.
15. Extract dates in `YYYY/MM/DD` format.
16. Find repeated adjacent words such as `the the`.
17. Find words that occur immediately after a colon.
18. Extract text between square brackets.
19. Replace all but the last four digits of a numeric string with `*`.
20. Use named groups to extract year, month, and day from a date.
21. Explain the difference between `search()`, `match()`, and `fullmatch()` with examples.
22. Demonstrate the difference between greedy and non-greedy matching.
23. Use `finditer()` to print each number and its position in a string.
24. Use `re.VERBOSE` to write a readable date pattern.
25. Use a lookahead to find numbers followed by a particular unit.
26. Use a lookbehind to find numbers preceded by a currency symbol.
27. Use `re.escape()` to search for a string containing regex-special characters.
28. Write a regex that matches a word only when it is not followed by a digit.
29. Compare the output of `findall()` with and without capturing groups.
30. Explain why a regex that checks an email-like format cannot prove that an email address exists.

## B. `sys` and Command-Line Programs

31. Write a program that prints the Python version and platform.
32. Display the path of the currently running Python executable.
33. Print all command-line arguments with their index.
34. Create a command-line greeting program that accepts a name.
35. Create a program that accepts two numbers and prints their sum.
36. Validate the number of command-line arguments before accessing them.
37. Create a command-line program that returns a non-zero exit status for invalid input.
38. Write a program that prints an error message using `sys.stderr`.
39. Read all standard input using `sys.stdin.read()`.
40. Display the entries in `sys.path`.
41. Explain the difference between `sys.version` and `sys.version_info`.
42. Explain why `sys.getsizeof()` does not report the complete memory used by a nested list.

## C. Environment Variables

43. Read an environment variable and provide a default value.
44. Set an environment variable for the current Python process and read it back.
45. Remove an environment variable safely.
46. Convert an environment variable containing a port number to an integer.
47. Parse a debug setting using accepted values such as `true`, `false`, `1`, and `0`.
48. Write a configuration checker for three required environment variables.
49. Explain the difference between `os.getenv("NAME")` and `os.environ["NAME"]`.
50. Explain why setting `os.environ` does not permanently update the operating system's user environment.
51. Create a `.env.example` file with placeholder configuration values.
52. Explain why a real `.env` file should normally be excluded from Git.
53. Write a program that loads a `.env` file using `python-dotenv`.
54. Explain why secrets should not be printed in application logs.

## D. Integrated Practice

55. Build a command-line email-like string validator.
56. Build a log analyzer that counts log levels.
57. Build a text-file inspector that reports lines, words, numbers, and email-like strings.
58. Build a command-line file search tool supporting literal and regex searches.
59. Build a small application whose name, mode, and port are read from environment variables.
60. Build a configuration checker that exits with a useful status code when required settings are missing.

---

# Part I — Interview and Revision Questions

## Regular Expressions

1. What is a regular expression?
2. Why are raw strings commonly used for regex patterns in Python?
3. What is the difference between `\d`, `\w`, and `\s`?
4. What is the difference between `*`, `+`, and `?`?
5. What is the difference between greedy and non-greedy matching?
6. Explain the purpose of `^`, `$`, `\A`, and `\Z`.
7. What is a word boundary (`\b`)?
8. What is the difference between a character class and a group?
9. What is the difference between capturing and non-capturing groups?
10. What does `re.search()` return?
11. How is `re.match()` different from `re.search()`?
12. When should `re.fullmatch()` be used?
13. What is the difference between `re.findall()` and `re.finditer()`?
14. What does `re.sub()` do?
15. What is the purpose of `re.split()`?
16. Why would you use `re.compile()`?
17. What information can be obtained from a match object?
18. What are named capturing groups?
19. What is a backreference?
20. What is a lookahead assertion?
21. What is a lookbehind assertion?
22. What is the difference between positive and negative lookahead?
23. What does `re.IGNORECASE` do?
24. What is the purpose of `re.MULTILINE`?
25. What does `re.DOTALL` change?
26. What is the purpose of `re.VERBOSE`?
27. Why can `findall()` return tuples instead of strings?
28. What is `re.escape()` used for?
29. Why should regex not be used as a complete parser for HTML?
30. Why does a successful email regex match not prove that an email address is valid in the real world?

## `sys` Module

31. What is the purpose of Python's `sys` module?
32. What information is stored in `sys.argv`?
33. Why are command-line arguments strings?
34. What is the difference between `sys.version` and `sys.version_info`?
35. What does `sys.executable` return?
36. What is `sys.path` used for?
37. What is stored in `sys.modules`?
38. What does `sys.exit()` do?
39. What is the difference between standard output and standard error?
40. What is the purpose of `sys.stdin`?
41. What does `sys.getsizeof()` measure?
42. Why should `sys.setrecursionlimit()` be used carefully?

## Environment Variables

43. What is an environment variable?
44. Why are environment variables useful for application configuration?
45. What is the difference between `os.getenv()` and `os.environ`?
46. What happens when a requested variable is missing from `os.environ`?
47. Why are environment variable values strings?
48. How can a program convert an environment variable to an integer?
49. What is the purpose of a `.env` file?
50. Does Python load `.env` files automatically?
51. What does `python-dotenv` do?
52. Why should `.env` files containing secrets be excluded from Git?
53. Do changes to `os.environ` permanently modify operating-system settings?
54. What is an `.env.example` file?
55. What should an application do when a required environment variable is missing?

## Integrated Questions

56. How can `sys.argv` and `re.fullmatch()` be combined in a command-line validator?
57. How can a log analyzer use regex and file handling together?
58. Why is it useful to centralize environment-variable loading in a configuration module?
59. How can a command-line program communicate failure to another program?
60. What precautions should be taken when handling secrets and user-supplied regex patterns?

---

# 29. Quick Summary

- A **regular expression** describes a text pattern.
- The `re` module provides functions for searching, matching, extracting, splitting, and replacing text.
- Use `search()` to find a match anywhere, `match()` to check from the beginning, and `fullmatch()` to require the whole string to match.
- Use `findall()` for a list of matches and `finditer()` when match objects and positions are useful.
- Use `compile()` for reusable patterns and named groups for readable extraction.
- The `sys` module provides interpreter information, command-line arguments, import paths, standard streams, and program-exit functionality.
- `sys.argv` contains strings, so validate the argument count and convert values before using them.
- Environment variables separate application configuration from source code.
- Use `os.getenv()` for optional settings and `os.environ["NAME"]` for required settings.
- Environment variables are strings and should be converted and validated.
- `.env` files are not loaded automatically by Python; a package such as `python-dotenv` can load them.
- Never commit or log real credentials.

**Day 25 connects text processing, command-line execution, and external configuration.** These skills help turn small Python scripts into configurable and reusable command-line tools.
