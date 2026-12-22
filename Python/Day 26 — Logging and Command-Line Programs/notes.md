# Day 26 — Logging and Command-Line Programs

## 1. Introduction

Day 26 focuses on two skills that help turn Python scripts into reliable tools:

- **Logging** — recording events that happen while a program runs, including normal progress, warnings, errors, and diagnostic details.
- **Command-line program design** — building programs that accept arguments, options, and input from a terminal, validate user input, perform tasks, and communicate results through output and exit codes.

Python provides the `logging` module for application logging and the `argparse` module for building command-line interfaces. Both are part of the Python standard library.

These concepts are useful in automation, data processing, backend applications, scheduled jobs, system utilities, and production software.

---

# Part A — Logging in Python

## 2. What Is Logging?

Logging is the process of recording information about events that occur while a program executes.

For example, a program might need to record:

- When it starts and finishes.
- Which file it is processing.
- Whether a record was skipped.
- Whether an operation succeeded.
- Why an operation failed.
- How long a task took.

A simple program often uses `print()` for output:

```python
print("Program started")
print("File processed")
print("Something went wrong")
```

However, `print()` is not a complete logging solution. It does not automatically provide severity levels, timestamps, logger names, configurable destinations, or structured control over which messages are displayed.

Python's `logging` module provides these capabilities.

```python
import logging

logging.warning("Disk space is getting low")
```

Example output:

```text
WARNING:root:Disk space is getting low
```

The exact output format can be configured.

---

## 3. Why Is Logging Important?

Logging helps developers and users understand what happened during execution.

### 3.1 Debugging

Logs help identify where and why a program failed.

### 3.2 Monitoring

Logs provide information about application activity and unusual conditions.

### 3.3 Error diagnosis

An error log can record the exception and relevant context, helping developers investigate the problem.

### 3.4 Auditing and traceability

For suitable applications, logs can record important operations and when they occurred. Security-sensitive audit trails may require additional controls beyond ordinary application logging.

### 3.5 Automation

When a script runs without a person watching the terminal, a log file can preserve information about its execution.

---

## 4. Logging Levels

Python's logging module defines standard severity levels.

| Level | Numeric value | Purpose |
|---|---:|---|
| `DEBUG` | 10 | Detailed diagnostic information useful during development |
| `INFO` | 20 | Confirmation that normal operations are working |
| `WARNING` | 30 | Something unexpected happened, or a condition may need attention |
| `ERROR` | 40 | An operation failed |
| `CRITICAL` | 50 | A serious failure may prevent the program from continuing |

Example:

```python
import logging

logging.debug("Loading configuration")
logging.info("Application started")
logging.warning("Configuration value is missing; using a default")
logging.error("Unable to read input file")
logging.critical("Application cannot continue")
```

By default, the root logger usually displays messages at `WARNING` and above. That is why `DEBUG` and `INFO` messages may not appear until logging is configured.

### Choosing the right level

- Use `DEBUG` for detailed information useful to developers.
- Use `INFO` for meaningful milestones and normal application events.
- Use `WARNING` when the program can continue, but attention may be needed.
- Use `ERROR` when a particular operation fails.
- Use `CRITICAL` for serious failures that may stop the application.

Do not label every message as `ERROR`. The level should communicate the seriousness of the event.

---

## 5. Basic Logging Functions

The `logging` module provides convenient functions:

```python
import logging

logging.debug("Debug message")
logging.info("Informational message")
logging.warning("Warning message")
logging.error("Error message")
logging.critical("Critical message")
```

These functions use the root logger.

For small experiments this is convenient. For reusable applications, create named loggers with `logging.getLogger()`.

---

## 6. Configuring Logging with `basicConfig()`

The `logging.basicConfig()` function provides a simple way to configure the root logger.

General syntax:

```python
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(name)s:%(message)s"
)
```

Important parameters:

| Parameter | Purpose |
|---|---|
| `level` | Minimum severity level to process |
| `format` | Format of each log record |
| `datefmt` | Format used for timestamps |
| `filename` | Write logs to a file |
| `filemode` | File opening mode, such as `"a"` or `"w"` |
| `stream` | Stream to write to, such as `sys.stdout` |
| `handlers` | Explicit list of handlers |
| `force` | Replace existing root handlers when set to `True` |

Example:

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logging.debug("Debugging information")
logging.info("Application started")
logging.warning("Low disk space")
```

Possible output:

```text
2026-12-08 10:00:00 | DEBUG | Debugging information
2026-12-08 10:00:00 | INFO | Application started
2026-12-08 10:00:00 | WARNING | Low disk space
```

The timestamp shown here is illustrative.

### Important: `basicConfig()` is normally a one-time setup

If the root logger already has handlers configured, another call to `basicConfig()` usually does nothing.

For a standalone script, configure logging near the start of the program. Use `force=True` only when you intentionally need to replace existing root configuration; it can remove handlers configured by other code.

---

## 7. Logging Format

The `format` parameter controls which fields appear in each log message.

Common formatting fields:

| Field | Meaning |
|---|---|
| `%(asctime)s` | Human-readable time when the record was created |
| `%(levelname)s` | Severity level name |
| `%(name)s` | Logger name |
| `%(message)s` | Formatted log message |
| `%(filename)s` | Source filename |
| `%(module)s` | Module name |
| `%(funcName)s` | Function name |
| `%(lineno)d` | Source line number |
| `%(process)d` | Process ID |
| `%(thread)d` | Thread ID |
| `%(pathname)s` | Full source pathname |

Example:

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format=(
        "%(asctime)s | %(levelname)s | "
        "%(name)s | %(filename)s:%(lineno)d | %(message)s"
    )
)

logging.info("User record loaded")
```

A useful development format often includes the timestamp, level, logger name, and message.

---

## 8. Logging to a File

To write logs to a file, provide the `filename` argument to `basicConfig()`.

```python
import logging

logging.basicConfig(
    filename="application.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logging.info("Application started")
logging.warning("Input file was empty")
logging.error("Unable to process a record")
```

The file is normally opened in append mode by default, so existing logs are retained.

### Using `filemode`

```python
logging.basicConfig(
    filename="application.log",
    filemode="w",
    level=logging.INFO
)
```

- `"a"` appends to the file.
- `"w"` overwrites the file when it is opened.

Use append mode for ongoing application logs unless there is a clear reason to start a new file.

### Console and file logging together

To send messages to both the terminal and a file, use handlers. This is explained later in this chapter.

---

## 9. Creating a Named Logger

A named logger is useful when an application contains multiple modules.

```python
import logging

logger = logging.getLogger(__name__)

logger.info("Processing started")
logger.warning("A record was skipped")
```

`__name__` gives the current module's name. This makes it easier to identify which module produced a log message.

A typical application can use a logger in each module:

```python
# data_loader.py
import logging

logger = logging.getLogger(__name__)

def load_data():
    logger.info("Loading data")
```

```python
# report.py
import logging

logger = logging.getLogger(__name__)

def create_report():
    logger.info("Creating report")
```

Configure logging once in the application's entry-point module. Other modules should normally obtain their own named loggers and use the shared logging configuration.

---

## 10. Logging with Variables

There are two common ways to include variable values in log messages.

Preferred logging style:

```python
import logging

logger = logging.getLogger(__name__)

filename = "students.csv"
record_count = 120

logger.info("Processed file %s with %d records", filename, record_count)
```

The logging module performs the message formatting when it needs to emit the record.

You can also use an f-string:

```python
logger.info(f"Processed file {filename} with {record_count} records")
```

The first style is generally preferred for logging because it can avoid formatting work when the message is filtered out.

Do not place passwords, API keys, tokens, or other secrets in log messages.

---

## 11. Logging Exceptions

When an exception occurs, logging can record its traceback.

### 11.1 `logger.exception()`

Use `logger.exception()` inside an exception handler. It logs at `ERROR` level and includes exception information.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

try:
    number = int("abc")
except ValueError:
    logger.exception("Could not convert input to an integer")
```

This records the exception type, message, and traceback.

### 11.2 `logger.error(..., exc_info=True)`

You can also include exception information explicitly:

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    logger.error("Calculation failed", exc_info=True)
```

Use `logger.exception()` when logging the active exception from an `except` block. Use `logger.error()` with `exc_info=True` when you need that explicit form.

### 11.3 Do not hide exceptions with logging

This is not sufficient:

```python
try:
    perform_operation()
except Exception:
    logger.exception("Operation failed")
```

If the caller needs to know that the operation failed, re-raise the exception or return an explicit failure result. Logging an exception does not automatically make the operation successful or handle the failure.

---

## 12. The Logging Architecture

Python logging is built around four main concepts:

<list marker="number" gap={2}>
  <list-item>
    **Logger**

    The object application code uses to create log records. Obtain one with `logging.getLogger(name)`.
  </list-item>
  <list-item>
    **LogRecord**

    An object containing details about one logging event, including its message, level, time, and source information.
  </list-item>
  <list-item>
    **Handler**

    Determines where a log record is sent, such as a terminal, file, or network destination.
  </list-item>
  <list-item>
    **Formatter**

    Determines how a log record is converted into text for output.
  </list-item>
</list>

The flow is:

```text
Application code
      |
      v
    Logger
      |
      v
   LogRecord
      |
      v
   Handler(s)
      |
      v
   Formatter
      |
      v
Console / File / Other destination
```

### 12.1 Logger

Create a logger:

```python
logger = logging.getLogger("my_application")
```

Get the same named logger again:

```python
same_logger = logging.getLogger("my_application")
```

The logging system manages named loggers so modules can share a consistent logging hierarchy.

### 12.2 Handler

Common handlers:

| Handler | Purpose |
|---|---|
| `StreamHandler` | Sends logs to a stream, such as the console |
| `FileHandler` | Writes logs to a file |
| `RotatingFileHandler` | Rotates a file when it reaches a size limit |
| `TimedRotatingFileHandler` | Rotates a file at time intervals |
| `NullHandler` | Discards log records; often useful for library packages |

### 12.3 Formatter

A formatter controls the output layout:

```python
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
```

### 12.4 Connecting a handler and formatter

```python
import logging

logger = logging.getLogger("student_app")
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

logger.debug("This may be filtered by the handler")
logger.info("Application started")
```

A logger's level and a handler's level both affect whether a record is emitted. The record must pass the relevant filters along the logging path.

---

## 13. Logging to Both Console and File

A common application requirement is to show important messages in the terminal and preserve them in a log file.

```python
import logging

logger = logging.getLogger("my_app")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)

file_handler = logging.FileHandler(
    "application.log",
    encoding="utf-8"
)
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

logger.debug("Detailed diagnostic information")
logger.info("Application started")
logger.error("An operation failed")
```

In this example:

- `DEBUG` messages are written to the file.
- `INFO` and higher messages are written to the console.
- `INFO` and higher messages are also written to the file.

### Avoid duplicate messages

If a logger has its own handler and also propagates records to an ancestor logger that has another handler, a record may be emitted more than once.

Understand logger propagation and configure handlers in one deliberate place. Do not attach the same handlers repeatedly every time a function runs.

---

## 14. Rotating Log Files

A continuously growing log file can consume a large amount of disk space. Log rotation limits the size or age of individual log files.

### 14.1 `RotatingFileHandler`

Rotates a log file when it reaches a configured size.

```python
import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("rotating_app")
logger.setLevel(logging.INFO)

handler = RotatingFileHandler(
    "application.log",
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8"
)

handler.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
)

logger.addHandler(handler)

logger.info("Application event")
```

Parameters:

- `filename`: log file path.
- `maxBytes`: maximum file size before rotation.
- `backupCount`: number of backup files to retain.
- `encoding`: text encoding.

For example, the application may maintain the current file and a limited number of older backup files.

### 14.2 `TimedRotatingFileHandler`

Rotates a log file based on time.

```python
import logging
from logging.handlers import TimedRotatingFileHandler

logger = logging.getLogger("daily_app")
logger.setLevel(logging.INFO)

handler = TimedRotatingFileHandler(
    "application.log",
    when="midnight",
    interval=1,
    backupCount=7,
    encoding="utf-8"
)

handler.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
)

logger.addHandler(handler)
logger.info("Daily log entry")
```

Useful `when` values include:

- `"S"` — seconds.
- `"M"` — minutes.
- `"H"` — hours.
- `"D"` — days.
- `"midnight"` — at midnight.
- `"W0"` through `"W6"` — weekly rotation on a selected weekday.

Rotation behavior depends on the handler configuration and the timing of emitted records. For larger production systems, centralized logging infrastructure may be more appropriate.

---

## 15. Logging Best Practices

1. Configure logging once, near the application's entry point.
2. Use named loggers with `logging.getLogger(__name__)` in modules.
3. Choose meaningful levels instead of using `INFO` or `ERROR` for everything.
4. Include useful context such as filenames, record identifiers, and operation names.
5. Use `logger.exception()` inside exception handlers when a traceback is useful.
6. Avoid logging passwords, access tokens, API keys, personal information, or other sensitive data.
7. Avoid excessive logging inside very large loops.
8. Use file rotation for applications that produce ongoing logs.
9. Do not configure the root logger repeatedly from imported modules.
10. Avoid duplicate handlers and duplicate log messages.
11. Prefer parameterized logging messages when inserting variable values.
12. Do not swallow an exception merely because it has been logged.
13. Use consistent timestamps and formats across application modules.
14. Treat log files as operational data: protect access and define retention rules where appropriate.

---

# Part B — Command-Line Programs

## 16. What Is a Command-Line Interface?

A **command-line interface (CLI)** allows users to interact with a program by entering commands in a terminal.

Examples:

```powershell
python app.py
python app.py --help
python app.py --name Vivek
python app.py --input students.csv --output report.csv
```

A CLI can accept:

- Positional arguments.
- Optional arguments.
- Flags.
- Values for options.
- Input from standard input.
- Commands or subcommands.

Command-line programs are useful for automation because they can be run manually, from scripts, or by scheduled jobs.

---

## 17. Ways to Read Command-Line Input

Python offers several approaches.

### 17.1 `input()`

Use `input()` when the program should ask the user questions interactively.

```python
name = input("Enter your name: ")
print(f"Hello, {name}")
```

### 17.2 `sys.argv`

Use `sys.argv` to access raw command-line arguments.

```python
import sys

print(sys.argv)
```

Run:

```powershell
python greet.py Vivek
```

This is useful for very small scripts, but manual parsing becomes difficult when there are many options.

### 17.3 `argparse`

The `argparse` module is the standard-library tool for building command-line interfaces.

It supports:

- Positional arguments.
- Optional arguments.
- Type conversion.
- Default values.
- Required options.
- Choices and validation.
- Automatic help messages.
- Error messages for invalid arguments.

For most non-trivial command-line programs, prefer `argparse` over manually processing `sys.argv`.

---

## 18. Introduction to `argparse`

Import the module:

```python
import argparse
```

Create a parser:

```python
parser = argparse.ArgumentParser(
    description="A simple greeting program"
)
```

Add an argument:

```python
parser.add_argument("name", help="Name of the person")
```

Parse the arguments:

```python
args = parser.parse_args()
```

Access the value:

```python
print(f"Hello, {args.name}!")
```

Complete program:

```python
import argparse

parser = argparse.ArgumentParser(
    description="A simple greeting program"
)

parser.add_argument(
    "name",
    help="Name of the person"
)

args = parser.parse_args()

print(f"Hello, {args.name}!")
```

Save it as `greet.py`.

Run:

```powershell
python greet.py Vivek
```

Output:

```text
Hello, Vivek!
```

Display help:

```powershell
python greet.py --help
```

`argparse` automatically generates a help message from the parser description and argument definitions.

---

## 19. Positional Arguments

A positional argument is identified by its position in the command.

Example:

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument("first")
parser.add_argument("second")

args = parser.parse_args()

print(args.first)
print(args.second)
```

Run:

```powershell
python app.py apple mango
```

Output:

```text
apple
mango
```

Positional arguments are commonly used for required values such as filenames, source directories, or search terms.

### Multiple values with `nargs`

The `nargs` parameter controls how many values an argument accepts.

| Value | Meaning |
|---|---|
| `1` | Exactly one value |
| `?` | Zero or one value |
| `*` | Zero or more values |
| `+` | One or more values |
| Integer such as `3` | Exactly that many values |

Example:

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "numbers",
    nargs="+",
    type=float,
    help="One or more numbers"
)

args = parser.parse_args()

print(args.numbers)
print(sum(args.numbers))
```

Run:

```powershell
python total.py 10 20 30
```

Output:

```text
[10.0, 20.0, 30.0]
60.0
```

---

## 20. Optional Arguments

Optional arguments are normally introduced with one or two hyphens.

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "--name",
    help="Name of the user"
)

args = parser.parse_args()

print(args.name)
```

Run:

```powershell
python app.py --name Vivek
```

The value is available as `args.name`.

### Short and long option names

```python
parser.add_argument(
    "-n",
    "--name",
    help="Name of the user"
)
```

Both forms are accepted:

```powershell
python app.py -n Vivek
python app.py --name Vivek
```

### Default values

```python
parser.add_argument(
    "--language",
    default="English",
    help="Preferred language"
)
```

If the user does not supply the option, the program receives `"English"`.

### Required optional arguments

```python
parser.add_argument(
    "--input",
    required=True,
    help="Input file path"
)
```

Although it is an optional-style argument syntactically, `required=True` makes the user provide it.

Use required options only when they genuinely make sense for the command.

---

## 21. Type Conversion with `type`

By default, argument values are strings. Use `type` to convert them.

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "--age",
    type=int,
    help="Age in years"
)

args = parser.parse_args()

print(args.age)
print(type(args.age))
```

Run:

```powershell
python app.py --age 21
```

The parsed value is an integer.

Common types:

- `str`
- `int`
- `float`

For more complex validation, use a custom conversion function.

```python
import argparse

def positive_integer(value):
    number = int(value)

    if number <= 0:
        raise argparse.ArgumentTypeError("Value must be greater than zero")

    return number


parser = argparse.ArgumentParser()
parser.add_argument("--count", type=positive_integer)

args = parser.parse_args()
print(args.count)
```

If conversion or validation fails, `argparse` displays an error message and exits with a non-zero status.

---

## 22. Choices and Validation

Use `choices` when an argument must be one of a fixed set of values.

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "--operation",
    choices=["add", "subtract", "multiply", "divide"],
    required=True
)

args = parser.parse_args()
print(args.operation)
```

Run:

```powershell
python calculator.py --operation add
```

If the user provides an unsupported choice, `argparse` reports the valid options.

You can combine `choices` with `type`:

```python
parser.add_argument(
    "--format",
    choices=["csv", "json", "txt"],
    default="csv"
)
```

For validations that depend on multiple arguments, validate after parsing and display a clear error when the combination is invalid.

---

## 23. Boolean Flags and `action`

A flag can turn an option on or off without requiring a separate value.

### 23.1 `store_true`

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(
    "--verbose",
    action="store_true",
    help="Enable verbose output"
)

args = parser.parse_args()

if args.verbose:
    print("Verbose mode enabled")
```

Run:

```powershell
python app.py --verbose
```

If supplied, `args.verbose` is `True`; otherwise it is `False`.

### 23.2 `store_false`

```python
parser.add_argument(
    "--no-cache",
    action="store_false",
    dest="cache"
)
```

This stores `False` in `args.cache` when `--no-cache` is supplied. Be deliberate about the default and option name.

### 23.3 Counting repeated flags

```python
parser.add_argument(
    "-v",
    "--verbose",
    action="count",
    default=0
)
```

Run:

```powershell
python app.py -vvv
```

The resulting value is `3`.

This can support increasing levels of diagnostic output.

---

## 24. Argument Groups

Argument groups organize help output into related sections.

```python
import argparse

parser = argparse.ArgumentParser(
    description="File processing utility"
)

input_group = parser.add_argument_group("Input options")

input_group.add_argument(
    "--input",
    required=True,
    help="Input file"
)

input_group.add_argument(
    "--encoding",
    default="utf-8",
    help="Input file encoding"
)

output_group = parser.add_argument_group("Output options")

output_group.add_argument(
    "--output",
    default="result.txt",
    help="Output file"
)

args = parser.parse_args()
```

Argument groups improve help-message organization. They do not automatically create separate subcommands.

---

## 25. Subcommands

Some command-line applications have multiple operations, each with its own arguments.

For example:

```powershell
python manage.py add
python manage.py list
python manage.py delete
```

Use `add_subparsers()` for this structure.

```python
import argparse

parser = argparse.ArgumentParser(
    description="Simple task manager"
)

subparsers = parser.add_subparsers(
    dest="command",
    required=True
)

# Add command
add_parser = subparsers.add_parser(
    "add",
    help="Add a task"
)
add_parser.add_argument("task")

# List command
subparsers.add_parser(
    "list",
    help="List all tasks"
)

# Delete command
delete_parser = subparsers.add_parser(
    "delete",
    help="Delete a task"
)
delete_parser.add_argument("task_id", type=int)

args = parser.parse_args()

if args.command == "add":
    print("Adding task:", args.task)

elif args.command == "list":
    print("Listing tasks")

elif args.command == "delete":
    print("Deleting task:", args.task_id)
```

The `required=True` setting for subparsers is available in modern Python versions. It makes the user choose a subcommand.

Subcommands are useful when a CLI has distinct operations with different arguments.

---

## 26. Handling Input and Output Streams

Command-line programs commonly use three standard streams:

- Standard input (`stdin`) for input.
- Standard output (`stdout`) for normal results.
- Standard error (`stderr`) for diagnostics and errors.

With `argparse`, input values usually come from arguments and options. A program can also support piped input.

Example using `sys.stdin`:

```python
import sys

text = sys.stdin.read()
print(text.upper())
```

In PowerShell, a text value can be piped to the program:

```powershell
"hello python" | python uppercase.py
```

For a CLI that supports both a filename and standard input, a common convention is to use `-` to represent standard input. The program must implement that behavior explicitly.

---

## 27. Exit Codes in Command-Line Programs

An exit code communicates whether a program completed successfully.

Common convention:

- `0` — success.
- Non-zero — failure or a particular unsuccessful condition.

Example:

```python
import sys

def main():
    try:
        number = int(input("Enter a number: "))
    except ValueError:
        print("Invalid number", file=sys.stderr)
        return 1

    print("Number:", number)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

`raise SystemExit(main())` exits the program using the integer returned by `main()`.

For an `argparse` program, invalid command-line syntax is normally handled by the parser, which displays a usage message and exits with a non-zero status.

A well-designed CLI should:

1. Print normal results to standard output.
2. Print error messages to standard error.
3. Return `0` on success.
4. Return a non-zero code on failure.
5. Avoid exposing internal tracebacks to ordinary users unless diagnostic mode is enabled.

---

## 28. Structuring a Command-Line Application

For a small application, a clean structure is:

```python
import argparse
import logging


def build_parser():
    parser = argparse.ArgumentParser(
        description="Example command-line application"
    )

    parser.add_argument(
        "--name",
        required=True,
        help="Name to process"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable detailed logging"
    )

    return parser


def configure_logging(verbose=False):
    level = logging.DEBUG if verbose else logging.INFO

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )


def run_application(name):
    logger = logging.getLogger(__name__)
    logger.info("Processing started")
    print(f"Hello, {name}!")
    logger.info("Processing completed")


def main():
    parser = build_parser()
    args = parser.parse_args()

    configure_logging(args.verbose)

    try:
        run_application(args.name)
    except Exception:
        logging.getLogger(__name__).exception("Application failed")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

This structure separates:

- Argument definition.
- Logging configuration.
- Main application logic.
- Program entry point.

In larger projects, put these parts in separate modules and keep the entry-point module small.

---

# Part C — Combining Logging and CLI Design

## 29. Practical Example: File Word Counter

Build a CLI that accepts an input file and optional output file. It counts words and logs what it does.

Save as `word_counter.py`:

```python
import argparse
import logging
from pathlib import Path


def build_parser():
    parser = argparse.ArgumentParser(
        description="Count words in a text file"
    )

    parser.add_argument(
        "input_file",
        type=Path,
        help="Path to the input text file"
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Optional path for saving the result"
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable detailed logging"
    )

    return parser


def count_words(file_path):
    logger = logging.getLogger(__name__)
    logger.info("Reading file: %s", file_path)

    text = file_path.read_text(encoding="utf-8")
    words = text.split()

    logger.info("Word counting completed")
    logger.debug("Total words: %d", len(words))

    return len(words)


def main():
    args = build_parser().parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    logger = logging.getLogger(__name__)

    try:
        total = count_words(args.input_file)

        result = f"Total words: {total}"

        if args.output:
            args.output.write_text(result + "\n", encoding="utf-8")
            logger.info("Result saved to %s", args.output)
        else:
            print(result)

    except FileNotFoundError:
        logger.error("Input file does not exist: %s", args.input_file)
        return 1
    except PermissionError:
        logger.error("Permission denied while accessing a file")
        return 1
    except UnicodeDecodeError:
        logger.exception("Input file could not be decoded as UTF-8")
        return 1
    except OSError:
        logger.exception("File operation failed")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Run:

```powershell
python word_counter.py sample.txt
```

Enable detailed logs:

```powershell
python word_counter.py sample.txt --verbose
```

Save the result:

```powershell
python word_counter.py sample.txt --output result.txt
```

The example uses whitespace splitting, so punctuation remains attached to words. A more advanced word counter could use tokenization or regular expressions.

---

## 30. Practical Example: CSV Processing CLI

This example accepts an input CSV file, an output file, and a selected column. It logs progress and handles common file errors.

Save as `csv_processor.py`:

```python
import argparse
import csv
import logging
from pathlib import Path


def build_parser():
    parser = argparse.ArgumentParser(
        description="Extract a column from a CSV file"
    )

    parser.add_argument(
        "input_file",
        type=Path,
        help="Input CSV file"
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("output.csv"),
        help="Output CSV file"
    )

    parser.add_argument(
        "-c",
        "--column",
        required=True,
        help="Column name to extract"
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true"
    )

    return parser


def process_csv(input_file, output_file, column):
    logger = logging.getLogger(__name__)

    with input_file.open("r", newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)

        if reader.fieldnames is None:
            raise ValueError("The input CSV has no header row")

        if column not in reader.fieldnames:
            raise ValueError(f"Column not found: {column}")

        with output_file.open("w", newline="", encoding="utf-8") as target:
            writer = csv.DictWriter(target, fieldnames=[column])
            writer.writeheader()

            row_count = 0

            for row in reader:
                writer.writerow({column: row.get(column, "")})
                row_count += 1

    logger.info("Processed %d rows", row_count)
    return row_count


def main():
    args = build_parser().parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    try:
        process_csv(args.input_file, args.output, args.column)
    except (FileNotFoundError, PermissionError, OSError):
        logging.getLogger(__name__).exception("CSV file operation failed")
        return 1
    except ValueError as error:
        logging.getLogger(__name__).error("%s", error)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Run:

```powershell
python csv_processor.py students.csv --column name
```

Choose an output path:

```powershell
python csv_processor.py students.csv --column name --output names.csv
```

Enable debug logging:

```powershell
python csv_processor.py students.csv --column name --verbose
```

---

## 31. Testing a Command-Line Program

A CLI should be tested with different combinations of valid and invalid inputs.

For a file-processing tool, test cases might include:

| Test case | Expected behavior |
|---|---|
| Valid input file | Process successfully |
| Missing input file | Show a clear error |
| Missing required option | Parser displays usage and an error |
| Unsupported option value | Parser rejects it |
| Empty input file | Handle it without crashing |
| File with unexpected encoding | Show a useful error |
| Output path without permission | Report the failure |
| Verbose flag supplied | Display additional diagnostic logs |
| Help option supplied | Display usage information |

### Testing `argparse` help

Every parser created with `ArgumentParser` automatically supports:

```powershell
python app.py --help
```

Help output should explain what the program does and how its arguments are used.

### Testing exit codes in PowerShell

After running a program, inspect `$LASTEXITCODE`:

```powershell
python app.py invalid-input
$LASTEXITCODE
```

The value is the exit code of the most recently executed native program.

---

## 32. Common CLI Design Mistakes

1. **Unclear argument names:** Use names such as `input_file`, `output_file`, and `--verbose`.
2. **No help description:** Provide a useful parser description and help text for arguments.
3. **Missing validation:** Validate paths, choices, ranges, and combinations of arguments.
4. **Poor error messages:** Tell users what went wrong and how to correct it.
5. **Wrong output stream:** Use standard error for errors and standard output for normal results.
6. **No exit status:** Return non-zero when an operation fails.
7. **Mixing all logic into argument parsing:** Keep parsing separate from the actual task.
8. **Unexpected overwrites:** Be clear when an output file will be replaced.
9. **Uncontrolled tracebacks:** Log diagnostic details while displaying an appropriate message to ordinary users.
10. **Too many options:** Keep the interface focused and consistent.

---

# Part D — Logging and CLI Quick Reference

## 33. Logging Quick Reference

| Need | Code |
|---|---|
| Create a logger | `logging.getLogger(__name__)` |
| Configure root logging | `logging.basicConfig(...)` |
| Debug message | `logger.debug(...)` |
| Information message | `logger.info(...)` |
| Warning message | `logger.warning(...)` |
| Error message | `logger.error(...)` |
| Critical message | `logger.critical(...)` |
| Log active exception | `logger.exception(...)` |
| Create console handler | `logging.StreamHandler()` |
| Create file handler | `logging.FileHandler("app.log")` |
| Create rotating handler | `RotatingFileHandler(...)` |
| Create time-based rotating handler | `TimedRotatingFileHandler(...)` |
| Create formatter | `logging.Formatter(...)` |

## 34. `argparse` Quick Reference

| Need | Code |
|---|---|
| Create parser | `argparse.ArgumentParser()` |
| Add positional argument | `parser.add_argument("name")` |
| Add optional argument | `parser.add_argument("--name")` |
| Add short and long forms | `parser.add_argument("-n", "--name")` |
| Convert type | `type=int` |
| Set default | `default="value"` |
| Make an option required | `required=True` |
| Restrict accepted values | `choices=[...]` |
| Accept multiple values | `nargs="+"` |
| Create boolean flag | `action="store_true"` |
| Count repeated flags | `action="count"` |
| Parse arguments | `parser.parse_args()` |
| Create subcommands | `parser.add_subparsers()` |
| Display help | `--help` |

## 35. Command-Line Design Checklist for Reference

When designing a CLI, consider these questions:

- Is the command name or purpose clear?
- Are required inputs obvious?
- Are optional arguments named consistently?
- Does `--help` explain usage?
- Are invalid values rejected?
- Are defaults documented?
- Are errors sent to standard error?
- Does the program return a meaningful exit code?
- Can the program be used in scripts and automation?
- Does verbose mode provide useful diagnostics without exposing secrets?

---

# Part E — Practical Tasks

Complete these tasks in your `practice.py` file. Use separate functions and a `main()` function where appropriate. Configure logging once in the entry point.

## Task 1: Basic Logging Demonstration

Create a program that emits one message at each standard logging level. Configure the format to include timestamp, level, logger name, and message.

Experiment with different minimum logging levels and observe which messages appear.

## Task 2: Log to a File

Create a program that records its start time, completion time, and important operations in `application.log`.

Use UTF-8 encoding and append mode. Verify that running the program multiple times preserves earlier log entries.

## Task 3: Exception Logging

Create a calculator that handles invalid numeric input and division by zero. Log exceptions with traceback information where appropriate. Do not expose unnecessary internal details to the user.

## Task 4: Named Loggers

Create two modules, `data_loader.py` and `report_generator.py`. Give each module a named logger using `logging.getLogger(__name__)`.

Configure logging in the main program and observe how the logger names identify the source module.

## Task 5: Rotating Log File

Create a logger using `RotatingFileHandler`. Set a small maximum file size and a limited backup count. Generate enough log messages to observe rotation.

## Task 6: Greeting CLI

Create a CLI that accepts a name as a positional argument and an optional greeting language. Use `argparse`, defaults, and choices.

## Task 7: CLI Calculator

Accept two numbers and an operation. Support addition, subtraction, multiplication, and division. Validate inputs and return a non-zero exit code when an operation fails.

## Task 8: File Information CLI

Accept a file path and display its name, extension, size, and line count. Add a verbose flag and log the processing steps.

## Task 9: CSV Column Extractor

Accept an input CSV file, an output path, and a column name. Validate that the column exists and write the selected column to a new CSV file.

## Task 10: Task Manager CLI

Create a small task manager with subcommands:

- `add` — add a task.
- `list` — display tasks.
- `delete` — delete a task by ID.

Store tasks in a JSON file. Log important operations and handle missing or invalid data.

## Task 11: Application Log Analyzer

Accept a log file path and count the number of `DEBUG`, `INFO`, `WARNING`, `ERROR`, and `CRITICAL` records. Display a summary and allow the user to filter by a selected level.

## Task 12: Mini File Backup CLI

Accept a source directory and destination directory. Copy files while preserving metadata where appropriate. Add options for verbose logging and a dry-run mode that reports planned operations without copying files. Handle invalid paths and log failures.

---

# Part F — Independent Practice Questions

Try these independently. Focus on understanding the behavior of each logging feature and command-line argument.

## A. Logging Fundamentals

1. What is logging, and why is it useful?
2. Demonstrate all five standard logging levels.
3. Configure logging to display `DEBUG` and higher messages.
4. Configure a format containing timestamp, level, and message.
5. Write log messages to a file.
6. Explain the difference between `print()` and logging.
7. Create a named logger using `__name__`.
8. Log a message containing a filename and record count.
9. Demonstrate how changing the logging level affects output.
10. Explain why `basicConfig()` may not change an already configured root logger.

## B. Logging Configuration and Architecture

11. What is a logger?
12. What is a `LogRecord`?
13. What is a handler?
14. What is a formatter?
15. Explain the flow of a log record from application code to its destination.
16. Create a `StreamHandler` and attach a formatter.
17. Create a `FileHandler` and write messages to a file.
18. Send `DEBUG` messages to a file and `INFO` messages to the console.
19. Explain logger and handler levels.
20. What is logger propagation?
21. How can duplicate log messages occur?
22. What is the purpose of `RotatingFileHandler`?
23. What is the purpose of `TimedRotatingFileHandler`?
24. Configure a rotating handler with three backup files.
25. Configure a time-based handler that rotates daily.

## C. Exception Logging and Best Practices

26. Use `logger.exception()` to record a caught exception.
27. Explain the difference between `logger.error()` and `logger.exception()`.
28. What does `exc_info=True` do?
29. Why should exceptions not be silently swallowed after logging?
30. List information that should never be written to ordinary application logs.
31. Explain why logging every iteration of a huge loop may be inefficient.
32. Design a consistent logging format for a multi-module application.

## D. Command-Line Fundamentals

33. What is a command-line interface?
34. What is the difference between positional and optional arguments?
35. Create a program that accepts a name as a positional argument.
36. Create an optional `--age` argument with integer conversion.
37. Add short and long forms for an option.
38. Use a default value for an optional argument.
39. Restrict an argument to a fixed list of choices.
40. Create a boolean `--verbose` flag.
41. Use `nargs="+"` to accept multiple values.
42. Explain how `argparse` generates help output.
43. Create an argument group for input-related options.
44. Explain when `sys.argv` is sufficient and when `argparse` is preferable.

## E. CLI Validation and Structure

45. Create a custom `argparse` type function that accepts only positive integers.
46. Create a CLI with two subcommands.
47. Create a task manager CLI with `add`, `list`, and `delete` commands.
48. Explain why argument parsing should be separate from application logic.
49. Write a `main()` function that returns an exit code.
50. Explain the purpose of `raise SystemExit(main())`.
51. Send an error message to `sys.stderr`.
52. Explain the difference between standard output and standard error.
53. Test a command-line program with missing arguments.
54. Test a command-line program with invalid choices.
55. Inspect a program's exit code in PowerShell.

## F. Integrated Practice

56. Build a file-processing CLI with logging to both console and file.
57. Build a CSV analyzer with input, output, and verbose options.
58. Build a log analyzer that filters messages by severity.
59. Build a backup CLI with a dry-run flag.
60. Build a JSON-backed task manager with subcommands and logging.

---

# Part G — Interview and Revision Questions

## Logging

1. What is the Python `logging` module?
2. Why is logging preferred over using `print()` throughout an application?
3. What are the five standard logging levels?
4. What is the default severity threshold of the root logger?
5. What is the purpose of `logging.basicConfig()`?
6. What does the `level` parameter control?
7. What does the `format` parameter control?
8. What is the difference between a root logger and a named logger?
9. Why is `logging.getLogger(__name__)` commonly used?
10. What is a `LogRecord`?
11. What is a logging handler?
12. What is a logging formatter?
13. What is the difference between `StreamHandler` and `FileHandler`?
14. How can an application log to both a file and the console?
15. What is logger propagation?
16. How can duplicate logging output occur?
17. What is the purpose of `logger.exception()`?
18. What is the difference between `logger.error()` and `logger.exception()`?
19. How can logging include a traceback?
20. What is the purpose of `RotatingFileHandler`?
21. What is the difference between size-based and time-based log rotation?
22. Why should logging configuration generally be performed once?
23. Why should sensitive values not be written to logs?
24. How should logging be organized in a multi-module project?
25. What is the difference between logging an exception and handling it?

## Command-Line Programs

26. What is a command-line interface?
27. What is the purpose of Python's `argparse` module?
28. What is the difference between positional and optional arguments?
29. What does `ArgumentParser()` create?
30. What does `add_argument()` do?
31. What does `parse_args()` return?
32. How does `argparse` generate help messages?
33. What is the purpose of the `type` parameter?
34. What is the purpose of `choices`?
35. What is the purpose of `default`?
36. What does `required=True` mean for an optional argument?
37. What is the purpose of `nargs`?
38. What is the difference between `store_true` and `store_false`?
39. How can repeated flags be counted?
40. What are argument groups?
41. What are subcommands, and when should they be used?
42. How can custom validation be implemented in `argparse`?
43. Why should command-line errors be sent to standard error?
44. What is an exit code?
45. Why is exit code `0` conventionally used for success?
46. How can a CLI communicate failure to a shell script?
47. What is the purpose of a `main()` function?
48. Why is `if __name__ == "__main__":` used?
49. What is the purpose of `raise SystemExit(main())`?
50. How can a CLI support both normal and verbose output?

## Integrated Design

51. How can logging and `argparse` work together?
52. How would you design a command-line CSV processor?
53. How would you make a file-processing script suitable for scheduled automation?
54. How would you prevent a CLI from overwriting an existing file unexpectedly?
55. How would you test a CLI's success and failure paths?
56. How would you decide which events deserve `WARNING` or `ERROR`?
57. Why should application logic not depend directly on parsed command-line arguments?
58. How can log rotation help a long-running application?
59. What should a useful error message contain?
60. What design choices make a command-line program reusable and maintainable?

---

# 36. Quick Summary

- **Logging** records meaningful events that occur while a program runs.
- Python's `logging` module provides `DEBUG`, `INFO`, `WARNING`, `ERROR`, and `CRITICAL` levels.
- `logging.basicConfig()` provides a simple way to configure logging.
- Named loggers created with `logging.getLogger(__name__)` help organize logs across modules.
- Handlers decide where records go; formatters decide how records look.
- `FileHandler` writes logs to a file, while rotating handlers manage log-file growth.
- `logger.exception()` records the active exception and traceback from an exception handler.
- A **CLI** lets users interact with a program through terminal commands.
- `sys.argv` provides raw command-line arguments, while `argparse` provides structured parsing and validation.
- `argparse` supports positional arguments, optional arguments, types, defaults, choices, flags, and subcommands.
- A well-designed CLI provides useful help, validates inputs, sends errors to standard error, and returns meaningful exit codes.
- Logging and command-line arguments work together to create scripts that are easier to operate, debug, automate, and maintain.

**Day 26 connects application diagnostics with command-line design.** These skills prepare you to build Python utilities that can be run reliably by people, shell scripts, and automated workflows.
