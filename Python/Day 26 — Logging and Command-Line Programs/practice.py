import argparse
import csv
import json
import logging
import logging.handlers
import shutil
import sys
import tempfile
from pathlib import Path
from datetime import datetime

QUESTIONS = {}
SECTIONS = [
    ("Logging Fundamentals", 1, 10),
    ("Logging Configuration and Architecture", 11, 25),
    ("Exception Logging and Best Practices", 26, 32),
    ("Command-Line Fundamentals", 33, 44),
    ("CLI Validation and Structure", 45, 55),
    ("Integrated Practice", 56, 60),
]

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "practice_output"
OUTPUT_DIR.mkdir(exist_ok=True)


def question(number, title):
    """Register a demo function in the menu."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


def heading(text):
    print(f"\n{text}\n{'-' * len(text)}")


def reset_logging():
    """Remove existing root handlers so each logging demo is repeatable."""
    root = logging.getLogger()
    for handler in root.handlers[:]:
        root.removeHandler(handler)
        handler.close()
    root.setLevel(logging.WARNING)


def configure_basic(level=logging.DEBUG, filename=None,
                    fmt="%(asctime)s | %(levelname)s | %(message)s"):
    reset_logging()
    logging.basicConfig(
        level=level,
        filename=filename,
        format=fmt,
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True,  # reconfigure even if basicConfig was called earlier
    )


def make_logger(name, level=logging.DEBUG, handlers=None, propagate=False):
    logger = logging.getLogger(name)
    logger.handlers.clear()
    logger.setLevel(level)
    logger.propagate = propagate
    for handler in handlers or []:
        logger.addHandler(handler)
    return logger


def demo_file(name):
    return OUTPUT_DIR / name


# ==========================================================================
# A. LOGGING FUNDAMENTALS
# ==========================================================================

@question(1, "What logging is and why it is useful")
def q1():
    heading("Logging")
    print("Logging records events that happen while a program runs.")
    print("It helps with debugging, monitoring, auditing and diagnosing failures.")
    configure_basic()
    logging.info("Application started")
    logging.warning("Configuration file was not found; using defaults")
    logging.error("A sample error occurred")


@question(2, "Demonstrate all five standard logging levels")
def q2():
    configure_basic(logging.DEBUG, fmt="%(levelname)s: %(message)s")
    logger = logging.getLogger("levels")
    logger.debug("Detailed diagnostic information")
    logger.info("Normal application event")
    logger.warning("Something unexpected, but the program can continue")
    logger.error("An operation failed")
    logger.critical("A serious failure may prevent the application from continuing")


@question(3, "Configure logging to display DEBUG and higher")
def q3():
    configure_basic(logging.DEBUG, fmt="%(levelname)s: %(message)s")
    logging.debug("DEBUG is visible")
    logging.info("INFO is visible")
    logging.warning("WARNING is visible")


@question(4, "Format logs with timestamp, level and message")
def q4():
    configure_basic(
        logging.DEBUG,
        fmt="%(asctime)s | %(levelname)s | %(message)s"
    )
    logging.info("This line contains timestamp, level and message")


@question(5, "Write log messages to a file")
def q5():
    path = demo_file("basic.log")
    configure_basic(logging.DEBUG, filename=str(path))
    logging.info("This message is stored in the file")
    logging.error("A sample file log error")
    print(f"Wrote log messages to: {path}")


@question(6, "Difference between print() and logging")
def q6():
    print("print(): direct output, no severity, timestamps or built-in filtering.")
    configure_basic(logging.DEBUG, fmt="%(levelname)s: %(message)s")
    logging.debug("logging: severity-aware and configurable")
    logging.info("Can be sent to console, files or multiple destinations")
    logging.warning("Can include timestamps, module names and exception details")


@question(7, "Create a named logger using __name__")
def q7():
    configure_basic(logging.DEBUG, fmt="%(name)s | %(levelname)s | %(message)s")
    logger = logging.getLogger(__name__)
    logger.info("The logger name is the current module name: %s", __name__)


@question(8, "Log a filename and record count")
def q8():
    configure_basic(logging.INFO, fmt="%(levelname)s | %(message)s")
    filename, record_count = "students.csv", 125
    logging.info("Processed file %s; records=%d", filename, record_count)


@question(9, "Show how changing the logging level affects output")
def q9():
    logger = logging.getLogger("level_demo")
    logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(handler)
    logger.propagate = False
    for level in (logging.DEBUG, logging.WARNING):
        print(f"\nLogger level set to {logging.getLevelName(level)}:")
        logger.setLevel(level)
        logger.debug("debug message")
        logger.info("info message")
        logger.warning("warning message")


@question(10, "Why basicConfig() may not change an already configured root logger")
def q10():
    reset_logging()
    logging.basicConfig(level=logging.WARNING, format="FIRST: %(message)s")
    logging.basicConfig(level=logging.DEBUG, format="SECOND: %(message)s")
    logging.info("Not displayed: the second basicConfig call is ignored")
    logging.warning("Uses FIRST format because root already has a handler")
    print("basicConfig() normally does nothing when root handlers already exist.")
    print("Use force=True (Python 3.8+) or remove existing handlers to reconfigure.")


# ==========================================================================
# B. LOGGING CONFIGURATION AND ARCHITECTURE
# ==========================================================================

@question(11, "What is a logger?")
def q11():
    print("A Logger is the object application code calls: debug(), info(), warning(),")
    print("error(), critical() and exception(). It decides whether a record is enabled")
    print("and passes enabled records to its handlers.")


@question(12, "What is a LogRecord?")
def q12():
    configure_basic(logging.DEBUG, fmt="%(name)s | %(levelname)s | %(message)s")
    logger = logging.getLogger("record_demo")
    record = logger.makeRecord(
        logger.name, logging.INFO, __file__, 12,
        "Example record: %s", ("hello",), None
    )
    print("LogRecord stores event data such as name, level, pathname, line number,")
    print("message arguments, timestamp and exception information.")
    print("name:", record.name, "| level:", record.levelname)
    print("pathname:", record.pathname, "| line:", record.lineno)
    print("formatted message:", record.getMessage())


@question(13, "What is a handler?")
def q13():
    print("A Handler sends log records somewhere: console, file, email, network, etc.")
    configure_basic(logging.INFO)
    logger = logging.getLogger("handler_demo")
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("CUSTOM HANDLER: %(message)s"))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    logger.propagate = False
    logger.info("Sent through StreamHandler")


@question(14, "What is a formatter?")
def q14():
    print("A Formatter converts a LogRecord into readable text.")
    configure_basic(logging.DEBUG)
    logger = logging.getLogger("formatter_demo")
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(
        "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
    ))
    logger.handlers.clear()
    logger.addHandler(handler)
    logger.propagate = False
    logger.warning("Formatted record")


@question(15, "Explain the flow of a log record")
def q15():
    print("1. Application calls logger.info(...)")
    print("2. Logger checks its effective level.")
    print("3. A LogRecord is created.")
    print("4. The record is passed to eligible handlers.")
    print("5. Each handler checks its own level and applies its formatter.")
    print("6. The handler emits the result to its destination.")
    print("7. With propagation enabled, the record may travel to parent loggers.")


@question(16, "Create a StreamHandler and attach a formatter")
def q16():
    reset_logging()
    logger = make_logger("stream_example")
    handler = logging.StreamHandler()
    handler.setLevel(logging.DEBUG)
    handler.setFormatter(logging.Formatter("%(levelname)s :: %(message)s"))
    logger.addHandler(handler)
    logger.debug("This appears in the console")


@question(17, "Create a FileHandler and write messages to a file")
def q17():
    reset_logging()
    path = demo_file("file_handler.log")
    logger = make_logger("file_example")
    handler = logging.FileHandler(path, mode="w", encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    logger.info("Saved by FileHandler")
    logger.error("Another file entry")
    handler.close()
    print(f"Check: {path}")


@question(18, "Send DEBUG to file and INFO to console")
def q18():
    reset_logging()
    logger = make_logger("split_destinations")
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(logging.Formatter("CONSOLE %(levelname)s: %(message)s"))
    file_handler = logging.FileHandler(demo_file("debug_and_info.log"), mode="w", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s: %(message)s"))
    logger.addHandler(console)
    logger.addHandler(file_handler)
    logger.debug("DEBUG: file only")
    logger.info("INFO: console and file")
    for handler in logger.handlers:
        handler.close()
    print("File:", demo_file("debug_and_info.log"))


@question(19, "Explain logger levels and handler levels")
def q19():
    print("Logger level: filters records before they are passed to handlers.")
    print("Handler level: filters records that reach that particular handler.")
    print("A record must pass both checks to be emitted by that handler.")
    print("Example: logger DEBUG + console INFO + file DEBUG => DEBUG goes to file only.")


@question(20, "What is logger propagation?")
def q20():
    reset_logging()
    root = logging.getLogger()
    root.setLevel(logging.DEBUG)
    root_handler = logging.StreamHandler()
    root_handler.setFormatter(logging.Formatter("ROOT received: %(message)s"))
    root.addHandler(root_handler)
    child = logging.getLogger("myapp.module")
    child.setLevel(logging.DEBUG)
    child.propagate = True
    child.info("This child record reaches the root handler")
    child.propagate = False
    child.info("This record does not reach the root handler")
    reset_logging()


@question(21, "How duplicate log messages occur")
def q21():
    reset_logging()
    root = logging.getLogger()
    root.setLevel(logging.INFO)
    root.addHandler(logging.StreamHandler())
    child = logging.getLogger("app.child")
    child.setLevel(logging.INFO)
    child.addHandler(logging.StreamHandler())
    child.propagate = True
    print("The next message appears twice: once at child and once at root.")
    child.info("Duplicate caused by child handler plus propagation")
    reset_logging()
    print("Fix: remove the redundant handler or set child.propagate = False.")


@question(22, "Purpose of RotatingFileHandler")
def q22():
    print("RotatingFileHandler limits a log file by size.")
    print("When maxBytes is reached, the current file is renamed and a new file starts.")
    print("backupCount controls how many old files are retained.")


@question(23, "Purpose of TimedRotatingFileHandler")
def q23():
    print("TimedRotatingFileHandler starts a new log file at a time interval,")
    print("such as midnight or every hour. It is useful for daily log archives.")


@question(24, "Configure a rotating handler with three backup files")
def q24():
    reset_logging()
    logger = make_logger("size_rotation")
    handler = logging.handlers.RotatingFileHandler(
        demo_file("rotating.log"), maxBytes=500, backupCount=3, encoding="utf-8"
    )
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    for i in range(30):
        logger.info("Log entry %02d - sample text to demonstrate size rotation", i)
    handler.close()
    print("Created rotating.log and, if size was exceeded, up to three backups.")


@question(25, "Configure a time-based handler that rotates daily")
def q25():
    reset_logging()
    logger = make_logger("daily_rotation")
    handler = logging.handlers.TimedRotatingFileHandler(
        demo_file("daily.log"), when="midnight", interval=1,
        backupCount=7, encoding="utf-8"
    )
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    logger.info("Daily rotating log example")
    handler.close()
    print("Configured midnight rotation with seven backup files.")
    print("Rotation occurs when the handler next emits after the rollover time.")


# ==========================================================================
# C. EXCEPTION LOGGING AND BEST PRACTICES
# ==========================================================================

@question(26, "Use logger.exception() to record a caught exception")
def q26():
    configure_basic(logging.ERROR, fmt="%(levelname)s: %(message)s")
    logger = logging.getLogger("exception_demo")
    try:
        result = 10 / 0
    except ZeroDivisionError:
        logger.exception("Calculation failed")
    else:
        print(result)


@question(27, "Difference between logger.error() and logger.exception()")
def q27():
    configure_basic(logging.ERROR, fmt="%(levelname)s: %(message)s")
    logger = logging.getLogger("error_vs_exception")
    try:
        int("not-a-number")
    except ValueError:
        logger.error("Conversion failed: plain error message")
        logger.exception("Conversion failed: includes traceback")
    print("exception() is intended inside an except block and includes exception info.")


@question(28, "What does exc_info=True do?")
def q28():
    configure_basic(logging.ERROR)
    logger = logging.getLogger("exc_info_demo")
    try:
        {}["missing"]
    except KeyError:
        logger.error("Lookup failed", exc_info=True)
    print("exc_info=True attaches the active exception traceback to the log record.")


@question(29, "Why exceptions should not be silently swallowed after logging")
def q29():
    print("Logging records the failure; it does not repair it.")
    print("If code continues as if the operation succeeded, it may corrupt data or")
    print("produce misleading results. Re-raise, return an explicit failure, or recover")
    print("only when the program has a valid recovery strategy.")


@question(30, "Information that should never be written to ordinary logs")
def q30():
    for item in (
        "Passwords and authentication tokens",
        "API keys, private keys and session cookies",
        "Full payment-card or bank-account credentials",
        "Sensitive personal or health information unless strictly authorized",
        "秘密 answers or other authentication factors",
    ):
        print("-", item)
    print("Prefer redaction, masking, access controls, retention limits and encryption.")


@question(31, "Why logging every iteration of a huge loop can be inefficient")
def q31():
    print("Per-iteration logging can slow processing, generate huge files,")
    print("increase disk and storage costs, obscure useful warnings, and expose data.")
    print("Prefer periodic progress logs, counters, summaries or DEBUG-level details.")
    configure_basic(logging.INFO, fmt="%(levelname)s: %(message)s")
    total = 10000
    for i in range(1, total + 1):
        if i % 2500 == 0:
            logging.info("Processed %d of %d records", i, total)


@question(32, "Design a consistent logging format for a multi-module application")
def q32():
    print("Recommended format:")
    print("%(asctime)s %(levelname)s %(name)s %(filename)s:%(lineno)d - %(message)s")
    print("Use logging.getLogger(__name__) in every module, configure handlers once")
    print("at the application entry point, and let module loggers propagate to it.")
    configure_basic(logging.DEBUG,
                    fmt="%(asctime)s %(levelname)s %(name)s %(filename)s:%(lineno)d - %(message)s")
    logger = logging.getLogger("app.csv.loader")
    logger.info("Loaded input data")


# ==========================================================================
# D. COMMAND-LINE FUNDAMENTALS
# ==========================================================================

def parse_demo(parser, args):
    """Parse a supplied list so the demo can be run from the menu safely."""
    return parser.parse_args(args)


@question(33, "What is a command-line interface?")
def q33():
    print("A CLI lets a user operate a program by typing commands and options.")
    print("Example: python app.py report.csv --verbose")
    print("It is useful for automation, scripts, servers and repeatable workflows.")


@question(34, "Positional arguments vs optional arguments")
def q34():
    print("Positional: identified by position and usually required, e.g. input.csv.")
    print("Optional: identified by a flag such as --output result.csv or -v.")
    print("argparse uses positional names without leading dashes and options with dashes.")


@question(35, "Accept a name as a positional argument")
def q35():
    parser = argparse.ArgumentParser(description="Greet a person")
    parser.add_argument("name", help="name of the person")
    args = parse_demo(parser, ["Vivek"])
    print(f"Hello, {args.name}!")


@question(36, "Optional --age argument with integer conversion")
def q36():
    parser = argparse.ArgumentParser()
    parser.add_argument("--age", type=int, required=True, help="age in years")
    args = parse_demo(parser, ["--age", "21"])
    print("Age:", args.age, "| Python type:", type(args.age).__name__)


@question(37, "Add short and long forms for an option")
def q37():
    parser = argparse.ArgumentParser()
    parser.add_argument("-o", "--output", help="output filename")
    args = parse_demo(parser, ["-o", "result.txt"])
    print("Output:", args.output)
    print("Use either -o result.txt or --output result.txt.")


@question(38, "Use a default value for an optional argument")
def q38():
    parser = argparse.ArgumentParser()
    parser.add_argument("--format", default="csv", help="output format")
    args = parse_demo(parser, [])
    print("Default format:", args.format)


@question(39, "Restrict an argument to a fixed list of choices")
def q39():
    parser = argparse.ArgumentParser()
    parser.add_argument("--level", choices=["beginner", "intermediate", "advanced"],
                        default="beginner")
    args = parse_demo(parser, ["--level", "advanced"])
    print("Selected level:", args.level)
    print("argparse rejects values outside the choices.")


@question(40, "Create a boolean --verbose flag")
def q40():
    parser = argparse.ArgumentParser()
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parse_demo(parser, ["--verbose"])
    print("Verbose enabled:", args.verbose)
    print("Without the flag, store_true defaults to False.")


@question(41, 'Use nargs="+" to accept multiple values')
def q41():
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+", help="one or more filenames")
    args = parse_demo(parser, ["a.csv", "b.csv", "c.csv"])
    print("Files:", args.files)


@question(42, "How argparse generates help output")
def q42():
    parser = argparse.ArgumentParser(description="Example CSV utility")
    parser.add_argument("input", help="input CSV path")
    parser.add_argument("-o", "--output", help="output path")
    parser.add_argument("-v", "--verbose", action="store_true")
    print(parser.format_help())
    print("In a real terminal, argparse automatically displays help for -h/--help.")


@question(43, "Create an argument group for input-related options")
def q43():
    parser = argparse.ArgumentParser()
    group = parser.add_argument_group("Input options")
    group.add_argument("--encoding", default="utf-8")
    group.add_argument("--delimiter", default=",")
    print(parser.format_help())


@question(44, "When sys.argv is sufficient and when argparse is preferable")
def q44():
    print("sys.argv is sufficient for tiny scripts with a fixed, very simple argument list.")
    print("argparse is preferable for multiple options, types, defaults, choices, validation,")
    print("subcommands and automatic help/error messages.")


# ==========================================================================
# E. CLI VALIDATION AND STRUCTURE
# ==========================================================================

def positive_int(value):
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


@question(45, "Custom argparse type accepting only positive integers")
def q45():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=positive_int)
    args = parse_demo(parser, ["--count", "5"])
    print("Validated count:", args.count)
    print("Try --count 0 or --count abc in a real CLI to see validation errors.")


@question(46, "Create a CLI with two subcommands")
def q46():
    parser = argparse.ArgumentParser(prog="student")
    subparsers = parser.add_subparsers(dest="command", required=True)
    add_parser = subparsers.add_parser("add", help="add a student")
    add_parser.add_argument("name")
    list_parser = subparsers.add_parser("list", help="list students")
    args = parse_demo(parser, ["add", "Asha"])
    print("Command:", args.command)
    print("Name:", args.name)
    print("Other subcommand: student list")


TASK_FILE = OUTPUT_DIR / "tasks.json"


def load_tasks(path=TASK_FILE):
    if not path.exists():
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks, path=TASK_FILE):
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


@question(47, "Task manager CLI with add, list and delete commands")
def q47():
    parser = argparse.ArgumentParser(prog="tasks")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("description")
    sub.add_parser("list")
    delete = sub.add_parser("delete")
    delete.add_argument("task_id", type=positive_int)
    examples = [
        ["add", "Revise Python logging"],
        ["list"],
        ["delete", "1"],
    ]
    for argv in examples:
        args = parser.parse_args(argv)
        tasks = load_tasks()
        if args.command == "add":
            new_id = max((t["id"] for t in tasks), default=0) + 1
            tasks.append({"id": new_id, "description": args.description})
            save_tasks(tasks)
            print(f"Added task {new_id}: {args.description}")
        elif args.command == "list":
            print("Tasks:", tasks or "(empty)")
        else:
            updated = [t for t in tasks if t["id"] != args.task_id]
            if len(updated) == len(tasks):
                print(f"Task {args.task_id} not found")
            else:
                save_tasks(updated)
                print(f"Deleted task {args.task_id}")
    print("Persistent task data:", TASK_FILE)


@question(48, "Why argument parsing should be separate from application logic")
def q48():
    print("Keep parse_args() in a CLI layer and business operations in normal functions.")
    print("Benefits: easier unit testing, reuse from other interfaces, simpler debugging,")
    print("and no need to construct command-line arguments to call core functionality.")


def main_returning_code(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--fail", action="store_true")
    args = parser.parse_args(argv)
    if args.fail:
        print("An example operation failed.", file=sys.stderr)
        return 1
    print("Operation completed.")
    return 0


@question(49, "Write a main() function that returns an exit code")
def q49():
    print("main() returns 0 for success and a non-zero integer for failure.")
    print("Example successful return code:", main_returning_code([]))
    print("Example failure return code:", main_returning_code(["--fail"]))


@question(50, "Purpose of raise SystemExit(main())")
def q50():
    print("if __name__ == '__main__':")
    print("    raise SystemExit(main())")
    print("This runs main() and passes its returned integer to the operating system")
    print("as the process exit status. Zero conventionally means success.")


@question(51, "Send an error message to sys.stderr")
def q51():
    print("This is normal output", file=sys.stdout)
    print("This is an error/diagnostic message", file=sys.stderr)


@question(52, "Standard output vs standard error")
def q52():
    print("stdout: normal program results; commonly redirected to a file or pipe.")
    print("stderr: errors and diagnostics; can be redirected separately.")
    print("PowerShell example: python app.py 1>out.txt 2>errors.txt")


@question(53, "Test a command-line program with missing arguments")
def q53():
    parser = argparse.ArgumentParser(prog="copytool")
    parser.add_argument("source")
    parser.add_argument("destination")
    try:
        parse_demo(parser, ["source.txt"])
    except SystemExit as exc:
        print("argparse stopped with exit code:", exc.code)
    print("A real invocation missing a required positional argument prints usage and an error.")


@question(54, "Test a command-line program with invalid choices")
def q54():
    parser = argparse.ArgumentParser(prog="exporter")
    parser.add_argument("--format", choices=["csv", "json"])
    try:
        parse_demo(parser, ["--format", "xml"])
    except SystemExit as exc:
        print("Invalid choice rejected; exit code:", exc.code)


@question(55, "Inspect a program's exit code in PowerShell")
def q55():
    print("Run your program:")
    print("    python .\\app.py")
    print("Then inspect the most recent native program exit code:")
    print("    $LASTEXITCODE")
    print("To test a failure path:")
    print("    python .\\app.py --fail")
    print("    $LASTEXITCODE")


# ==========================================================================
# F. INTEGRATED PRACTICE
# ==========================================================================

def build_app_logger(name, log_file, verbose=False):
    logger = logging.getLogger(name)
    logger.handlers.clear()
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.INFO)
    console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s %(filename)s:%(lineno)d %(message)s"
    ))
    logger.addHandler(console)
    logger.addHandler(file_handler)
    return logger


@question(56, "File-processing CLI with console and file logging")
def q56():
    source = demo_file("sample_input.txt")
    source.write_text("alpha\nbeta\ngamma\n", encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default=str(source))
    parser.add_argument("--verbose", action="store_true")
    args = parse_demo(parser, ["--verbose"])
    logger = build_app_logger("file_processor", demo_file("file_processor.log"), args.verbose)
    try:
        lines = Path(args.input).read_text(encoding="utf-8").splitlines()
        logger.debug("Read input file %s", args.input)
        logger.info("Processed %d lines from %s", len(lines), args.input)
        print("Lines:", lines)
    except OSError:
        logger.exception("Could not process input file")
        raise
    finally:
        for handler in logger.handlers:
            handler.close()


@question(57, "CSV analyzer with input, output and verbose options")
def q57():
    source = demo_file("sales.csv")
    output = demo_file("sales_summary.json")
    source.write_text("product,quantity\nPen,10\nBook,5\nBag,2\n", encoding="utf-8")
    parser = argparse.ArgumentParser(description="Count and summarize a CSV file")
    parser.add_argument("-i", "--input", default=str(source))
    parser.add_argument("-o", "--output", default=str(output))
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parse_demo(parser, ["--verbose"])
    logger = build_app_logger("csv_analyzer", demo_file("csv_analyzer.log"), args.verbose)
    try:
        with open(args.input, newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        summary = {"record_count": len(rows), "columns": list(rows[0]) if rows else []}
        Path(args.output).write_text(json.dumps(summary, indent=2), encoding="utf-8")
        logger.info("Analyzed %s: %d records", args.input, len(rows))
        logger.debug("Summary: %s", summary)
        print("Summary:", summary)
        print("Saved:", args.output)
    except (OSError, csv.Error):
        logger.exception("CSV analysis failed")
        raise
    finally:
        for handler in logger.handlers:
            handler.close()


@question(58, "Log analyzer that filters messages by severity")
def q58():
    source = demo_file("application_sample.log")
    source.write_text(
        "DEBUG: connecting\nINFO: started\nWARNING: slow response\n"
        "ERROR: request failed\nINFO: stopped\n", encoding="utf-8"
    )
    parser = argparse.ArgumentParser()
    parser.add_argument("--level", choices=["DEBUG", "INFO", "WARNING", "ERROR"], default="WARNING")
    args = parse_demo(parser, ["--level", "WARNING"])
    threshold = logging._nameToLevel[args.level]
    print(f"Messages at {args.level} or higher:")
    for line in source.read_text(encoding="utf-8").splitlines():
        severity = line.split(":", 1)[0]
        if logging._nameToLevel.get(severity, 0) >= threshold:
            print(line)


@question(59, "Backup CLI with a dry-run flag")
def q59():
    source = demo_file("backup_source.txt")
    destination = demo_file("backup_source.bak")
    source.write_text("Important practice data\n", encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("source", nargs="?", default=str(source))
    parser.add_argument("--destination", default=str(destination))
    parser.add_argument("--dry-run", action="store_true")
    args = parse_demo(parser, ["--dry-run"])
    if args.dry_run:
        print(f"DRY RUN: would copy {args.source} -> {args.destination}")
    else:
        shutil.copy2(args.source, args.destination)
        print("Backup created:", args.destination)
    print("Dry-run reports the action without changing the destination.")


@question(60, "JSON-backed task manager with subcommands and logging")
def q60():
    path = demo_file("integrated_tasks.json")
    log_path = demo_file("task_manager.log")
    parser = argparse.ArgumentParser(prog="taskmgr")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("description")
    sub.add_parser("list")
    delete = sub.add_parser("delete")
    delete.add_argument("task_id", type=positive_int)
    logger = build_app_logger("task_manager", log_path, verbose=True)
    examples = [["add", "Complete logging practice"], ["list"], ["delete", "1"]]
    try:
        for argv in examples:
            args = parser.parse_args(argv)
            tasks = load_tasks(path)
            if args.command == "add":
                task_id = max((t["id"] for t in tasks), default=0) + 1
                tasks.append({"id": task_id, "description": args.description})
                save_tasks(tasks, path)
                logger.info("Added task id=%d", task_id)
            elif args.command == "list":
                logger.info("Listing %d tasks", len(tasks))
                print(tasks or "(no tasks)")
            else:
                remaining = [t for t in tasks if t["id"] != args.task_id]
                if len(remaining) == len(tasks):
                    logger.warning("Task id=%d was not found", args.task_id)
                else:
                    save_tasks(remaining, path)
                    logger.info("Deleted task id=%d", args.task_id)
        print("Task data:", path)
        print("Log file:", log_path)
    except Exception:
        logger.exception("Task manager command failed")
        raise
    finally:
        for handler in logger.handlers:
            handler.close()


# ==========================================================================
# MENU
# ==========================================================================

def show_menu():
    print("\n" + "=" * 72)
    print("                 Python Logging & CLI Practice")
    print("=" * 72)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            title, _ = QUESTIONS[number]
            print(f"  {number:>2}. {title}")


def main():
    show_menu()
    while True:
        choice = input("\nQuestion number (m = menu, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            return 0
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Enter a number from 1 to 60.")
            continue
        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Q{number}: {title} ---")
        try:
            func()
        except (KeyboardInterrupt, EOFError):
            print("\n(Demo cancelled.)")
        except SystemExit as exc:
            # argparse uses SystemExit for help and invalid argument demonstrations.
            print(f"(argparse exited with code {exc.code})")
        except Exception as exc:
            print(f"Demo failed: {type(exc).__name__}: {exc}")
        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    raise SystemExit(main())
