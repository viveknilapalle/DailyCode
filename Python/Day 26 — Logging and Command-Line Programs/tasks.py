"""
logging_cli_projects.py
-----------------------
Twelve mini projects on the logging module and argparse command-line tools.

   1. Basic logging demonstration        7. CLI calculator
   2. Log to a file                      8. File information CLI
   3. Exception logging                  9. CSV column extractor
   4. Named loggers (two modules)       10. Task manager CLI
   5. Rotating log file                 11. Application log analyzer
   6. Greeting CLI                      12. Mini file backup CLI

"""

import argparse
import contextlib
import csv
import difflib
import importlib
import json
import logging
import math
import os
import re
import shlex
import shutil
import sys
from collections import Counter
from datetime import datetime
from logging.handlers import RotatingFileHandler
from pathlib import Path

# ======================================================================
#  SHARED SETUP
# ======================================================================
EXIT_OK, EXIT_FAILED, EXIT_USAGE = 0, 1, 2

BASE_DIR = Path(__file__).resolve().parent
FILES = BASE_DIR / "logging_cli_files"
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
LEVELS = [("DEBUG", logging.DEBUG), ("INFO", logging.INFO), ("WARNING", logging.WARNING),
          ("ERROR", logging.ERROR), ("CRITICAL", logging.CRITICAL)]
LEVEL_NAMES = [name for name, _ in LEVELS]

TASKS = {}  # {number: (title, function)}


def task(number, title):
    def register(func):
        TASKS[number] = (title, func)
        return func
    return register


def files_dir():
    FILES.mkdir(exist_ok=True)
    return FILES


def eprint(*items):
    print(*items, file=sys.stderr)


def reset_logger(name):
    """Return logger `name` with all of its handlers removed and closed (safe to call repeatedly)."""
    logger = logging.getLogger(name)
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()
    logger.setLevel(logging.NOTSET)
    logger.propagate = True
    return logger


def build_stream_logger(name, level, stream=None, fmt=LOG_FORMAT):
    """A logger that prints to the console at minimum level `level` and does not touch the root logger."""
    logger = reset_logger(name)
    handler = logging.StreamHandler(stream or sys.stdout)
    handler.setFormatter(logging.Formatter(fmt))
    logger.addHandler(handler)
    logger.setLevel(level)
    logger.propagate = False
    return logger


def configure_cli_logging(name, verbose=False, log_file=None):
    """Console handler on stderr (DEBUG when verbose, otherwise WARNING) plus an optional UTF-8 file handler."""
    logger = reset_logger(name)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    console = logging.StreamHandler(sys.stderr)
    console.setLevel(logging.DEBUG if verbose else logging.WARNING)
    console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(console)
    if log_file:
        try:
            file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
        except OSError as err:
            logger.warning("Cannot open log file %s (%s); continuing without it", log_file, err.strerror or err)
        else:
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(logging.Formatter(LOG_FORMAT))
            logger.addHandler(file_handler)
    return logger


def parse_or_exit(parser, argv):
    """argparse calls sys.exit() on errors and -h. Catch that so the menu keeps running."""
    try:
        return parser.parse_args(argv), None
    except SystemExit as exc:
        return None, exc.code if isinstance(exc.code, int) else EXIT_USAGE


def human_size(size):
    value = float(size)
    for unit in ("bytes", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{int(value)} {unit}" if unit == "bytes" else f"{value:.1f} {unit}"
        value /= 1024


def run_cli_task(main_function, default_args, hint):
    """Menu helper: run a command-line tool again and again with typed arguments."""
    print(hint)
    print("Press Enter for the default arguments, type your own, or q to go back.")
    print("Default:", " ".join(shlex.quote(a) for a in default_args))
    first = True
    while True:
        line = input("arguments> ").strip()
        if line.lower() == "q":
            return
        if not line and first:
            args = list(default_args)
        elif not line:
            continue
        else:
            try:
                args = shlex.split(line, posix=(os.name != "nt"))
            except ValueError as err:
                print("  Could not read the arguments:", err)
                continue
            args = [a[1:-1] if len(a) >= 2 and a[0] == a[-1] and a[0] in "\"'" else a for a in args]
        first = False
        print(f"[exit code {main_function(args)}]\n")


def tail(path, count=10):
    lines = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    return lines[-count:]


# ======================================================================
#  TASK 1 - BASIC LOGGING DEMONSTRATION
# ======================================================================
def emit_all(logger):
    logger.debug("Debug: detailed information for diagnosing problems")
    logger.info("Info: confirmation that things are working as expected")
    logger.warning("Warning: something unexpected happened, but the program continues")
    logger.error("Error: a problem prevented part of the work")
    logger.critical("Critical: the program may be unable to continue")


@task(1, "Basic logging demonstration")
def task1():
    print("Format:", LOG_FORMAT)

    print("\n--- A) No configuration at all ---")
    print("Only WARNING and above get through (Python's last-resort handler prints just the message):")
    emit_all(reset_logger("task1.unconfigured"))

    print("\n--- B) The same five messages at each minimum level ---")
    for index, (name, level) in enumerate(LEVELS):
        print(f"\nMinimum level {name}:")
        emit_all(build_stream_logger("task1.demo", level))
        print(f"  -> {5 - index} of 5 messages shown")

    print("\n--- C) Logger level and handler level both filter ---")
    print("Logger = DEBUG (accepts everything) but the handler = ERROR (prints only ERROR and above):")
    logger = build_stream_logger("task1.demo", logging.DEBUG)
    logger.handlers[0].setLevel(logging.ERROR)
    emit_all(logger)

    print("\n--- D) Your turn ---")
    choice = input(f"Minimum level to try ({'/'.join(LEVEL_NAMES)}; Enter = skip): ").strip().upper()
    if choice in LEVEL_NAMES:
        emit_all(build_stream_logger("task1.demo", dict(LEVELS)[choice]))
    elif choice:
        print("Unknown level, skipped.")


# ======================================================================
#  TASK 2 - LOG TO A FILE
# ======================================================================
def run_logged_program(log_path):
    """One run of a small 'application' that logs to `log_path` in append mode."""
    logger = reset_logger("task2.app")
    handler = logging.FileHandler(log_path, mode="a", encoding="utf-8")      # "a" = append, never truncate
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    logger.addHandler(handler)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    try:
        started = datetime.now()
        logger.info("Program started at %s", started.isoformat(timespec="seconds"))
        logger.info("Reading configuration")
        for item in ("Café ☕", "naïve résumé ✓", "日本語"):                    # non-ASCII text needs UTF-8
            logger.debug("Processing item %s", item)
        logger.warning("Disk space is running low (demo warning)")
        finished = datetime.now()
        logger.info("Program completed at %s (took %.3f seconds)", finished.isoformat(timespec="seconds"),
                    (finished - started).total_seconds())
    finally:
        reset_logger("task2.app")                                           # flush and close the file


@task(2, "Log to a file")
def task2():
    path = files_dir() / "application.log"
    text = input("How many times should the program run? (1-5, Enter = 2): ").strip()
    runs = int(text) if text.isdigit() and 1 <= int(text) <= 5 else 2
    before = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    starts_before = sum("Program started" in line for line in before)
    for _ in range(runs):
        run_logged_program(path)
    after = path.read_text(encoding="utf-8").splitlines()
    starts_after = sum("Program started" in line for line in after)
    print(f"\nLog file: {path}")
    print(f"Lines before: {len(before)} | lines after: {len(after)}")
    print(f"'Program started' entries: {starts_before} -> {starts_after}  (earlier runs are preserved)")
    print("\nLast lines:")
    for line in after[-8:]:
        print("  ", line)
    print("\nRun this task again: the file keeps growing because the mode is 'a' (append).")
    print("The non-ASCII text above was written and read back correctly because the encoding is UTF-8.")


# ======================================================================
#  TASK 3 - EXCEPTION LOGGING (CALCULATOR)
# ======================================================================
def parse_finite(text):
    value = float(text)
    if not math.isfinite(value):
        raise ValueError("not finite")
    return value


def calculate_line(line, logger):
    """Evaluate 'number operator number'. Returns the message to show the USER; details go to the log."""
    tokens = line.split()
    if len(tokens) != 3:
        logger.warning("Malformed input: %r", line)
        return "Please type: number operator number, for example  10 / 4"
    a_text, operator_text, b_text = tokens
    try:
        a, b = parse_finite(a_text), parse_finite(b_text)
    except ValueError:
        logger.warning("Invalid number in input %r", line)               # a user mistake: no traceback needed
        return "Both values must be valid numbers."
    try:
        if operator_text == "+":
            result = a + b
        elif operator_text == "-":
            result = a - b
        elif operator_text == "*":
            result = a * b
        elif operator_text == "/":
            result = a / b
        elif operator_text == "^":
            result = math.pow(a, b)
        else:
            logger.warning("Unsupported operator %r in %r", operator_text, line)
            return "Supported operators: + - * / ^"
    except ZeroDivisionError:
        logger.error("Division by zero in %r", line, exc_info=True)       # exc_info=True records the traceback
        return "Error: you cannot divide by zero."
    except OverflowError:
        logger.exception("Overflow in %r", line)                          # logger.exception() = error + traceback
        return "Error: the result is too large."
    except ValueError:
        logger.exception("Math domain error in %r", line)
        return "Error: that calculation has no real-number result."
    except Exception:                                                     # last safety net for surprises
        logger.exception("Unexpected failure for %r", line)
        return "Something went wrong. The details were saved to the log file."
    return f"{line.strip()} = {result:.10g}"


@task(3, "Exception logging (calculator)")
def task3():
    log_path = files_dir() / "calculator_errors.log"
    logger = reset_logger("task3.calculator")
    handler = logging.FileHandler(log_path, mode="a", encoding="utf-8")
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    logger.addHandler(handler)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    try:
        print("Scripted examples (what the USER sees):")
        for line in ("10 / 4", "10 / 0", "ten + 5", "2 ^ 10000", "5 +", "3 * 4"):
            print(f"  > {line:<10} {calculate_line(line, logger)}")
        print("\nTry your own: number operator number (+ - * / ^). Blank line to stop.")
        while True:
            line = input("calc> ").strip()
            if not line:
                break
            print("  ", calculate_line(line, logger))
    finally:
        reset_logger("task3.calculator")
    print(f"\nWhat went to the log file ({log_path.name}), including tracebacks that the user never saw:")
    for line in tail(log_path, 18):
        print("  ", line)


# ======================================================================
#  TASK 4 - NAMED LOGGERS (TWO MODULES)
# ======================================================================
DATA_LOADER_SOURCE = """# data_loader.py - reads student records from a CSV file.
import csv
import logging
from pathlib import Path

logger = logging.getLogger(__name__)          # __name__ is "data_loader", so every message is labelled with it


def load_students(path):
    path = Path(path)
    logger.info("Loading students from %s", path.name)
    if not path.exists():
        logger.error("File not found: %s", path)
        raise FileNotFoundError(path)
    students = []
    with path.open(newline="", encoding="utf-8") as handle:
        for number, row in enumerate(csv.DictReader(handle), start=2):
            logger.debug("Row %d: %s", number, row)
            try:
                row["score"] = float(row["score"])
            except (TypeError, ValueError):
                logger.warning("Row %d (%s): invalid score %r, ignoring it", number, row["name"], row["score"])
                row["score"] = None
            students.append(row)
    logger.info("Loaded %d students", len(students))
    return students
"""

REPORT_GENERATOR_SOURCE = """# report_generator.py - builds a text report from student records.
import logging

logger = logging.getLogger(__name__)          # __name__ is "report_generator"


def build_report(students):
    logger.info("Generating report for %d students", len(students))
    scores = [s["score"] for s in students if s["score"] is not None]
    skipped = len(students) - len(scores)
    if skipped:
        logger.warning("%d student(s) have no valid score and are excluded", skipped)
    if not scores:
        logger.error("No valid scores: cannot compute an average")
        return "No data."
    logger.debug("Scores used: %s", scores)
    average = sum(scores) / len(scores)
    return f"Students: {len(students)} | scored: {len(scores)} | average: {average:.1f} | best: {max(scores):.0f}"
"""

STUDENTS_CSV = """name,department,score
Asha,Physics,88
Ravi,Maths,72
Meena,Physics,
John,Chemistry,abc
Priya,Maths,95
"""


@contextlib.contextmanager
def root_logging(level, stream=None):
    """Configure the ROOT logger once, as a main program would, and undo it afterwards."""
    root = logging.getLogger()
    handler = logging.StreamHandler(stream or sys.stdout)
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    old_level = root.level
    root.addHandler(handler)
    root.setLevel(level)
    try:
        yield
    finally:
        root.removeHandler(handler)
        root.setLevel(old_level)


@task(4, "Named loggers (two modules)")
def task4():
    folder = files_dir() / "task4"
    folder.mkdir(exist_ok=True)
    (folder / "data_loader.py").write_text(DATA_LOADER_SOURCE, encoding="utf-8")
    (folder / "report_generator.py").write_text(REPORT_GENERATOR_SOURCE, encoding="utf-8")
    (folder / "students.csv").write_text(STUDENTS_CSV, encoding="utf-8")
    print(f"Created data_loader.py and report_generator.py in {folder}")

    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))
    data_loader = importlib.import_module("data_loader")
    report_generator = importlib.import_module("report_generator")
    importlib.reload(data_loader)
    importlib.reload(report_generator)
    main_logger = logging.getLogger(__name__)                 # the main program's own logger

    print("\n--- Main program configures logging once (root logger, level INFO) ---")
    with root_logging(logging.INFO):
        main_logger.info("Main program started")
        students = data_loader.load_students(folder / "students.csv")
        main_logger.info("Report: %s", report_generator.build_report(students))
    print("\nThe third column is the logger name: it tells you which module produced each message.")

    print("\n--- Experiment: DEBUG only for data_loader ---")
    logging.getLogger("data_loader").setLevel(logging.DEBUG)
    try:
        with root_logging(logging.INFO):
            students = data_loader.load_students(folder / "students.csv")
            report_generator.build_report(students)
    finally:
        logging.getLogger("data_loader").setLevel(logging.NOTSET)
    print("Only the data_loader debug lines appeared, because only that logger was lowered to DEBUG.")

    print("\n--- Experiment: an error raised in one module ---")
    with root_logging(logging.INFO):
        try:
            data_loader.load_students(folder / "missing.csv")
        except FileNotFoundError:
            main_logger.warning("Main program: could not load the file, stopping")
    print(f"\nLogger names seen: {data_loader.logger.name!r}, {report_generator.logger.name!r}, {main_logger.name!r}")
    print("(If a file is run directly as a script its __name__ is '__main__', which is why the main program shows that.)")


# ======================================================================
#  TASK 5 - ROTATING LOG FILE
# ======================================================================
@task(5, "Rotating log file")
def task5():
    folder = files_dir()
    for old in folder.glob("rotating_demo.log*"):
        old.unlink()
    path = folder / "rotating_demo.log"
    logger = reset_logger("task5.rotating")
    handler = RotatingFileHandler(path, maxBytes=1024, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    logger.propagate = False
    try:
        for number in range(1, 61):
            logger.info("Message number %02d - some padding text to make the line longer", number)
    finally:
        reset_logger("task5.rotating")
    print("Settings: maxBytes=1024, backupCount=3. Wrote 60 messages.\n")
    retained = 0
    print(f"{'File':<22}{'Size':>7}  Messages")
    for candidate in [path] + [path.with_name(f"{path.name}.{n}") for n in (1, 2, 3)]:
        if not candidate.exists():
            continue
        numbers = [int(m.group(1)) for m in re.finditer(r"Message number (\d+)", candidate.read_text(encoding="utf-8"))]
        retained += len(numbers)
        span = f"{numbers[0]} to {numbers[-1]}" if numbers else "-"
        print(f"{candidate.name:<22}{candidate.stat().st_size:>7}  {span}")
    print(f"\nRetained {retained} of 60 messages. The oldest messages were discarded when a 4th backup would have been needed.")
    print("rotating_demo.log is the newest; .1 is the next newest; .3 is the oldest kept.")


# ======================================================================
#  TASK 6 - GREETING CLI
# ======================================================================
GREETINGS = {"en": "Hello", "es": "Hola", "fr": "Bonjour", "de": "Hallo", "hi": "Namaste", "ta": "Vanakkam", "ja": "Konnichiwa"}


def build_greet_parser():
    parser = argparse.ArgumentParser(prog="greet", description="Greet someone in a chosen language.",
                                     epilog='Example: greet "Asha Rao" --language fr')
    parser.add_argument("name", help="the person to greet (use quotes for names with spaces)")
    parser.add_argument("-l", "--language", choices=sorted(GREETINGS), default="en",
                        help="greeting language (default: %(default)s)")
    return parser


def greet_main(argv):
    args, code = parse_or_exit(build_greet_parser(), argv)
    if args is None:
        return code
    name = args.name.strip()
    if not name:
        eprint("greet: error: the name cannot be empty")
        return EXIT_FAILED
    print(f"{GREETINGS[args.language]}, {name}!")
    return EXIT_OK


@task(6, "Greeting CLI (argparse)")
def task6():
    run_cli_task(greet_main, ["Asha", "--language", "es"],
                 "greet NAME [-l {" + ",".join(sorted(GREETINGS)) + "}]\nTry: Ravi | \"Asha Rao\" -l fr | Asha -l xx | -h")


# ======================================================================
#  TASK 7 - CLI CALCULATOR
# ======================================================================
def number_argument(text):
    """argparse type: an int or a finite float."""
    try:
        return int(text)
    except ValueError:
        pass
    try:
        value = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a number") from None
    if not math.isfinite(value):
        raise argparse.ArgumentTypeError(f"{text!r} is not a finite number")
    return value


CALC_OPERATIONS = {
    "add": ("+", lambda a, b: a + b),
    "subtract": ("-", lambda a, b: a - b),
    "multiply": ("*", lambda a, b: a * b),
    "divide": ("/", lambda a, b: a / b),
}


def format_result(value):
    if isinstance(value, int):
        return str(value)
    return str(int(value)) if value == int(value) and abs(value) < 1e15 else f"{value:.10g}"


def calc_main(argv):
    parser = argparse.ArgumentParser(prog="calc", description="Calculate with two numbers.",
                                     epilog="Example: calc 10 4 divide")
    parser.add_argument("first", type=number_argument, help="first number")
    parser.add_argument("second", type=number_argument, help="second number")
    parser.add_argument("operation", choices=sorted(CALC_OPERATIONS), help="operation to perform")
    args, code = parse_or_exit(parser, argv)
    if args is None:
        return code
    symbol, function = CALC_OPERATIONS[args.operation]
    try:
        result = function(args.first, args.second)
    except ZeroDivisionError:
        eprint("calc: error: division by zero is not allowed")
        return EXIT_FAILED
    if isinstance(result, float) and not math.isfinite(result):
        eprint("calc: error: the result is too large to represent")
        return EXIT_FAILED
    print(f"{format_result(args.first)} {symbol} {format_result(args.second)} = {format_result(result)}")
    return EXIT_OK


@task(7, "CLI calculator")
def task7():
    run_cli_task(calc_main, ["10", "4", "divide"],
                 "calc FIRST SECOND {add,subtract,multiply,divide}\nTry: 10 0 divide | -5 3 add | abc 2 add | 4 5 power | 1e308 10 multiply")


# ======================================================================
#  TASK 8 - FILE INFORMATION CLI
# ======================================================================
def count_lines(path):
    """Number of lines, or None for a binary file. Reads in chunks, so large files are fine."""
    lines, last_byte = 0, b""
    with open(path, "rb") as handle:
        first = True
        while chunk := handle.read(65536):
            if first and b"\x00" in chunk:
                return None
            first = False
            lines += chunk.count(b"\n")
            last_byte = chunk[-1:]
    return lines + (1 if last_byte and last_byte != b"\n" else 0)


def fileinfo_main(argv):
    parser = argparse.ArgumentParser(prog="fileinfo", description="Show basic information about a file.")
    parser.add_argument("path", help="path of the file to inspect")
    parser.add_argument("-v", "--verbose", action="store_true", help="log every processing step")
    args, code = parse_or_exit(parser, argv)
    if args is None:
        return code
    logger = configure_cli_logging("fileinfo", args.verbose)
    path = Path(args.path)
    logger.debug("Received path argument: %r", args.path)
    logger.debug("Checking whether the path exists")
    if not path.exists():
        logger.error("File not found: %s", path)
        return EXIT_FAILED
    if not path.is_file():
        logger.error("Not a regular file: %s", path)
        return EXIT_FAILED
    try:
        logger.debug("Reading file metadata")
        size = path.stat().st_size
        logger.debug("Size is %d bytes; counting lines", size)
        lines = count_lines(path)
    except OSError as err:
        logger.error("Cannot read %s: %s", path, err.strerror or err)
        return EXIT_FAILED
    logger.debug("Finished processing")
    print(f"Name      : {path.name}")
    print(f"Extension : {path.suffix or '(none)'}")
    print(f"Size      : {size} bytes ({human_size(size)})")
    print(f"Lines     : {lines if lines is not None else 'n/a (binary file)'}")
    return EXIT_OK


@task(8, "File information CLI")
def task8():
    sample = files_dir() / "sample_text.txt"
    if not sample.exists():
        sample.write_text("First line\nSecond line with more words\n\nFourth line, no newline at the end", encoding="utf-8")
    run_cli_task(fileinfo_main, [str(sample), "--verbose"],
                 "fileinfo PATH [-v]\nTry: <file> | -v | missing.txt | a folder path")


# ======================================================================
#  TASK 9 - CSV COLUMN EXTRACTOR
# ======================================================================
def csvcol_main(argv):
    parser = argparse.ArgumentParser(prog="csvcol", description="Copy one column of a CSV file into a new CSV file.")
    parser.add_argument("input", help="input CSV file (needs a header row)")
    parser.add_argument("output", help="output CSV file to create")
    parser.add_argument("column", help="name of the column to extract")
    parser.add_argument("-d", "--delimiter", default=",", help="field delimiter (default: comma)")
    parser.add_argument("-f", "--force", action="store_true", help="overwrite the output file if it exists")
    args, code = parse_or_exit(parser, argv)
    if args is None:
        return code
    source, target = Path(args.input), Path(args.output)
    if len(args.delimiter) != 1:
        eprint("csvcol: error: the delimiter must be a single character")
        return EXIT_FAILED
    if not source.is_file():
        eprint(f"csvcol: error: input file not found: {source}")
        return EXIT_FAILED
    if target.exists() and target.resolve() == source.resolve():
        eprint("csvcol: error: the output file must differ from the input file")
        return EXIT_FAILED
    if target.exists() and not args.force:
        eprint(f"csvcol: error: {target} already exists (use --force to overwrite)")
        return EXIT_FAILED
    try:
        with source.open(newline="", encoding="utf-8-sig") as handle:       # utf-8-sig also handles a BOM
            reader = csv.reader(handle, delimiter=args.delimiter)
            header = next(reader, None)
            if not header:
                eprint("csvcol: error: the input file is empty")
                return EXIT_FAILED
            header = [name.strip() for name in header]
            if args.column not in header:
                eprint(f"csvcol: error: column {args.column!r} not found. Available columns: {', '.join(header)}")
                close = difflib.get_close_matches(args.column, header, n=1)
                if close:
                    eprint(f"          Did you mean {close[0]!r}?")
                return EXIT_FAILED
            index = header.index(args.column)
            values = [row[index] if index < len(row) else "" for row in reader]
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("w", newline="", encoding="utf-8") as out:
            writer = csv.writer(out, delimiter=args.delimiter)
            writer.writerow([args.column])
            writer.writerows([[value] for value in values])
    except (OSError, csv.Error, UnicodeDecodeError) as err:
        eprint(f"csvcol: error: {err}")
        return EXIT_FAILED
    print(f"Wrote {len(values)} value(s) from column {args.column!r} to {target}")
    return EXIT_OK


@task(9, "CSV column extractor")
def task9():
    folder = files_dir()
    source = folder / "students.csv"
    if not source.exists():
        source.write_text(STUDENTS_CSV, encoding="utf-8")
    run_cli_task(csvcol_main, [str(source), str(folder / "names_only.csv"), "name", "--force"],
                 "csvcol INPUT OUTPUT COLUMN [-d DELIM] [-f]\nTry: <in> <out> department --force | <in> <out> nme | missing.csv out.csv name")


# ======================================================================
#  TASK 10 - TASK MANAGER CLI
# ======================================================================
DEFAULT_TASK_FILE = Path("tasks.json")


class TaskStoreError(Exception):
    """The task file cannot be read or understood."""


def load_tasks(path, logger):
    """Return (tasks, next_id). A missing or empty file means 'no tasks yet'. Invalid data raises TaskStoreError."""
    if not path.exists():
        logger.info("No task file yet at %s; starting empty", path)
        return [], 1
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as err:
        raise TaskStoreError(f"cannot read {path}: {err.strerror or err}") from err
    if not text.strip():
        logger.warning("Task file %s is empty; treating it as no tasks", path)
        return [], 1
    try:
        raw = json.loads(text)
    except json.JSONDecodeError as err:
        raise TaskStoreError(f"{path} is not valid JSON ({err.msg} at line {err.lineno}); fix or remove it") from err
    if isinstance(raw, dict) and isinstance(raw.get("tasks"), list):
        items, stored_next = raw["tasks"], raw.get("next_id", 1)
    elif isinstance(raw, list):
        items, stored_next = raw, 1
    else:
        raise TaskStoreError(f"{path} does not contain a task list")
    tasks = []
    for item in items:
        if isinstance(item, dict) and isinstance(item.get("id"), int) and isinstance(item.get("title"), str):
            tasks.append(item)
        else:
            logger.warning("Skipping a malformed task entry: %r", item)
    highest = max((t["id"] for t in tasks), default=0)
    next_id = max(stored_next if isinstance(stored_next, int) else 1, highest + 1)
    return tasks, next_id


def save_tasks(path, tasks, next_id):
    """Write atomically: write a temporary file, then replace the real one."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps({"next_id": next_id, "tasks": tasks}, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(temp, path)


def due_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a valid date (use YYYY-MM-DD)") from None
    return text


def build_tasks_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--file", default=argparse.SUPPRESS, help=f"JSON file to use (default: {DEFAULT_TASK_FILE})")
    common.add_argument("-v", "--verbose", action="store_true", default=argparse.SUPPRESS, help="also print log messages")
    parser = argparse.ArgumentParser(prog="tasks", description="A small task manager.")
    sub = parser.add_subparsers(dest="command", required=True, metavar="{add,list,delete}")
    add = sub.add_parser("add", parents=[common], help="add a task")
    add.add_argument("title", help="what needs to be done")
    add.add_argument("-p", "--priority", choices=["low", "medium", "high"], default="medium")
    add.add_argument("--due", type=due_date, help="due date as YYYY-MM-DD")
    listing = sub.add_parser("list", parents=[common], help="show tasks")
    listing.add_argument("-p", "--priority", choices=["low", "medium", "high"], help="only show this priority")
    delete = sub.add_parser("delete", parents=[common], help="delete a task by ID")
    delete.add_argument("id", type=int, help="ID shown by the list command")
    return parser


def tasks_main(argv):
    args, code = parse_or_exit(build_tasks_parser(), argv)
    if args is None:
        return code
    path = Path(getattr(args, "file", DEFAULT_TASK_FILE))
    verbose = getattr(args, "verbose", False)
    logger = configure_cli_logging("taskmanager", verbose, path.with_name("task_manager.log"))
    try:
        tasks, next_id = load_tasks(path, logger)
    except TaskStoreError as err:
        logger.error("%s", err)
        eprint(f"tasks: error: {err}")
        return EXIT_FAILED

    if args.command == "add":
        title = args.title.strip()
        if not title or len(title) > 200:
            eprint("tasks: error: the title must be 1 to 200 characters")
            return EXIT_FAILED
        task_record = {"id": next_id, "title": title, "priority": args.priority, "due": args.due,
                       "created": datetime.now().isoformat(timespec="seconds")}
        tasks.append(task_record)
        try:
            save_tasks(path, tasks, next_id + 1)
        except OSError as err:
            logger.error("Could not save %s: %s", path, err)
            eprint(f"tasks: error: could not save the task file ({err.strerror or err})")
            return EXIT_FAILED
        logger.info("Added task %d: %s", task_record["id"], title)
        print(f"Added task {task_record['id']}: {title}")
    elif args.command == "list":
        shown = [t for t in sorted(tasks, key=lambda t: t["id"]) if not args.priority or t.get("priority") == args.priority]
        logger.info("Listing %d of %d task(s)", len(shown), len(tasks))
        if not shown:
            print("No tasks.")
        else:
            print(f"{'ID':>3}  {'Priority':<9}{'Due':<12}Title")
            for t in shown:
                print(f"{t['id']:>3}  {t.get('priority', '-'):<9}{t.get('due') or '-':<12}{t['title']}")
    else:
        remaining = [t for t in tasks if t["id"] != args.id]
        if len(remaining) == len(tasks):
            logger.warning("Delete requested for unknown task id %d", args.id)
            eprint(f"tasks: error: no task with ID {args.id}")
            return EXIT_FAILED
        try:
            save_tasks(path, remaining, next_id)
        except OSError as err:
            logger.error("Could not save %s: %s", path, err)
            eprint(f"tasks: error: could not save the task file ({err.strerror or err})")
            return EXIT_FAILED
        logger.info("Deleted task %d", args.id)
        print(f"Deleted task {args.id}")
    return EXIT_OK


@task(10, "Task manager CLI")
def task10():
    store = files_dir() / "tasks.json"
    print(f"Tasks are stored in {store}")
    print("Because the menu runs inside one folder, include --file with the path above in every command.")
    run_cli_task(tasks_main, ["list", "--file", str(store)],
                 "tasks add TITLE [-p low|medium|high] [--due YYYY-MM-DD] | tasks list [-p P] | tasks delete ID   (all accept --file PATH and -v)\n"
                 "Try: add \"Buy milk\" -p high --file <path> | delete 99 --file <path> | add x --due 2026-13-01")


# ======================================================================
#  TASK 11 - APPLICATION LOG ANALYZER
# ======================================================================
RECORD_START_RE = re.compile(
    r"^(?P<time>\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(?:[.,]\d+)?)\W+(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL)\b(?P<rest>.*)$")

SAMPLE_APP_LOG = """2026-12-21 09:00:01,100 | INFO     | app | Application started
2026-12-21 09:00:01,250 | DEBUG    | app.db | Opening connection pool
2026-12-21 09:05:17,000 | WARNING  | app.disk | Disk usage at 85 percent
2026-12-21 09:10:42,512 | ERROR    | app.pay | Payment failed
Traceback (most recent call last):
  File "pay.py", line 10, in charge
    raise TimeoutError("gateway")
TimeoutError: gateway
2026-12-21 09:11:02,000 | INFO     | app.pay | Retrying payment
2026-12-21 09:12:30,330 | ERROR    | app.mail | Could not send receipt
2026-12-21 09:30:00,000 | CRITICAL | app | Database connection lost
2026-12-21 09:31:00,000 | INFO     | app | Reconnected to database
"""


def parse_log_records(lines):
    """Group lines into records. Returns (records, unparsed_count); a record is a dict with its continuation lines."""
    records, unparsed = [], 0
    for line in lines:
        match = RECORD_START_RE.match(line)
        if match:
            records.append({"time": match["time"], "level": match["level"], "text": line.rstrip(), "extra": []})
        elif records and line.strip():
            records[-1]["extra"].append(line.rstrip())        # e.g. a traceback belongs to the record above
        elif line.strip():
            unparsed += 1
    return records, unparsed


def loganalyze_main(argv):
    parser = argparse.ArgumentParser(prog="loganalyze", description="Count log records by level.")
    parser.add_argument("logfile", help="log file to analyse")
    parser.add_argument("-l", "--level", type=str.upper, choices=LEVEL_NAMES, help="show only records of this level")
    parser.add_argument("--limit", type=int, default=20, help="maximum records to show when filtering (0 = all)")
    args, code = parse_or_exit(parser, argv)
    if args is None:
        return code
    path = Path(args.logfile)
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except FileNotFoundError:
        eprint(f"loganalyze: error: file not found: {path}")
        return EXIT_FAILED
    except OSError as err:
        eprint(f"loganalyze: error: cannot read {path}: {err.strerror or err}")
        return EXIT_FAILED
    records, unparsed = parse_log_records(lines)
    counts = Counter(r["level"] for r in records)
    print(f"File: {path.name}")
    print(f"{'Level':<10}{'Count':>6}  Share")
    for name in LEVEL_NAMES:
        share = counts[name] / len(records) if records else 0
        print(f"{name:<10}{counts[name]:>6}  {share:>5.0%} {'#' * counts[name]}")
    print(f"{'Total':<10}{len(records):>6}   (unparsed lines: {unparsed})")
    if records:
        print(f"Time range: {records[0]['time']}  ->  {records[-1]['time']}")
    if args.level:
        chosen = [r for r in records if r["level"] == args.level]
        shown = chosen if args.limit == 0 else chosen[:args.limit]
        print(f"\n{args.level} records ({len(chosen)}):")
        for record in shown:
            print("  " + record["text"])
            for extra in record["extra"]:
                print("      " + extra)
        if len(chosen) > len(shown):
            print(f"  ... {len(chosen) - len(shown)} more (use --limit 0 to see all)")
    return EXIT_OK


@task(11, "Application log analyzer")
def task11():
    sample = files_dir() / "sample_app_levels.log"
    if not sample.exists():
        sample.write_text(SAMPLE_APP_LOG, encoding="utf-8")
    run_cli_task(loganalyze_main, [str(sample)],
                 "loganalyze LOGFILE [-l LEVEL] [--limit N]\nTry: <file> -l error | <file> -l critical | <file> -l trace | missing.log\n"
                 "(You can also analyse application.log from Task 2.)")


# ======================================================================
#  TASK 12 - MINI FILE BACKUP CLI
# ======================================================================
def needs_copy(source_file, target_file):
    """A file needs copying if it does not exist yet, or its size or modification time differ."""
    if not target_file.exists():
        return "new"
    source_stat, target_stat = source_file.stat(), target_file.stat()
    if source_stat.st_size != target_stat.st_size or abs(source_stat.st_mtime - target_stat.st_mtime) > 2:
        return "changed"
    return None


def backup_main(argv):
    parser = argparse.ArgumentParser(prog="backup", description="Copy files from a source folder to a destination folder.")
    parser.add_argument("source", help="folder to back up")
    parser.add_argument("destination", help="folder to copy into (created if needed)")
    parser.add_argument("-v", "--verbose", action="store_true", help="log every file")
    parser.add_argument("-n", "--dry-run", action="store_true", help="show what would be copied without copying anything")
    parser.add_argument("--log-file", help="also write log messages to this file")
    args, code = parse_or_exit(parser, argv)
    if args is None:
        return code
    logger = configure_cli_logging("backup", args.verbose, args.log_file)
    source, destination = Path(args.source), Path(args.destination)

    if not source.exists():
        logger.error("Source does not exist: %s", source)
        return EXIT_FAILED
    if not source.is_dir():
        logger.error("Source is not a directory: %s", source)
        return EXIT_FAILED
    source_resolved, destination_resolved = source.resolve(), destination.resolve()
    if destination.exists() and not destination.is_dir():
        logger.error("Destination exists but is not a directory: %s", destination)
        return EXIT_FAILED
    if destination_resolved == source_resolved or source_resolved in destination_resolved.parents:
        logger.error("The destination must not be the source folder or inside it")
        return EXIT_FAILED

    prefix = "[DRY RUN] " if args.dry_run else ""
    copied = skipped = failed = 0
    copied_bytes = 0
    logger.info("%sBacking up %s -> %s", prefix, source, destination)
    if not destination.exists():
        if args.dry_run:
            print(f"{prefix}would create folder {destination}")
        else:
            try:
                destination.mkdir(parents=True)
                logger.debug("Created destination %s", destination)
            except OSError as err:
                logger.error("Cannot create destination %s: %s", destination, err.strerror or err)
                return EXIT_FAILED

    for folder, dirnames, filenames in os.walk(source, followlinks=False):
        dirnames.sort()
        for filename in sorted(filenames):
            file_path = Path(folder) / filename
            relative = file_path.relative_to(source)
            target = destination / relative
            if file_path.is_symlink():
                logger.warning("Skipping symbolic link: %s", relative)
                skipped += 1
                continue
            try:
                reason = needs_copy(file_path, target)
                if reason is None:
                    logger.debug("Unchanged, skipping: %s", relative)
                    skipped += 1
                    continue
                size = file_path.stat().st_size
                if args.dry_run:
                    print(f"{prefix}would copy ({reason}): {relative}  [{human_size(size)}]")
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(file_path, target)              # copy2 keeps the modification time and permissions
                    logger.debug("Copied (%s): %s", reason, relative)
                copied += 1
                copied_bytes += size
            except OSError as err:
                logger.error("Failed to copy %s: %s", relative, err.strerror or err)
                failed += 1

    verb = "would be copied" if args.dry_run else "copied"
    print(f"{prefix}{copied} file(s) {verb} ({human_size(copied_bytes)}), {skipped} unchanged/skipped, {failed} failed.")
    return EXIT_FAILED if failed else EXIT_OK


def ensure_backup_sample():
    source = files_dir() / "backup_source"
    if not source.exists():
        (source / "docs" / "images").mkdir(parents=True)
        (source / "notes.txt").write_text("Remember to back up!\n", encoding="utf-8")
        (source / "docs" / "readme.md").write_text("# Project\nSome documentation.\n", encoding="utf-8")
        (source / "docs" / "images" / "data.csv").write_text("a,b\n1,2\n", encoding="utf-8")
    return source


@task(12, "Mini file backup CLI")
def task12():
    source = ensure_backup_sample()
    destination = files_dir() / "backup_destination"
    run_cli_task(backup_main, [str(source), str(destination), "--dry-run", "--verbose"],
                 "backup SOURCE DESTINATION [-v] [-n] [--log-file F]\n"
                 f"Try: the default (dry run), then the same paths with -v (a real copy), then again (all skipped);\n"
                 f"     edit a file in {source.name} and run again | a missing source | a destination inside the source")


# ======================================================================
#  MENU AND COMMAND-LINE DISPATCH
# ======================================================================
COMMANDS = {
    "greet": greet_main, "calc": calc_main, "fileinfo": fileinfo_main, "csvcol": csvcol_main,
    "tasks": tasks_main, "loganalyze": loganalyze_main, "backup": backup_main,
}


def show_menu():
    print("\n" + "=" * 56)
    print("      Logging and command-line projects")
    print("=" * 56)
    for number, (title, _) in TASKS.items():
        print(f"  {number:>2}. {title}")


def menu():
    show_menu()
    while True:
        choice = input("\nTask number (m = menu, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            return EXIT_OK
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in TASKS:
            print("Please enter a number from 1 to 12.")
            continue
        number = int(choice)
        print(f"\n--- Task {number}: {TASKS[number][0]} ---")
        try:
            TASKS[number][1]()
        except (KeyboardInterrupt, EOFError):
            print("\n(Task cancelled.)")


def entry_point(argv):
    arguments = argv[1:]
    if not arguments:
        return menu()
    command = arguments[0].lower()
    if command in COMMANDS:
        return COMMANDS[command](arguments[1:])
    eprint(f"Unknown command '{arguments[0]}'. Available: {', '.join(COMMANDS)} (or no arguments for the menu).")
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(entry_point(sys.argv))