"""
practice.py
-----------
Part G practical tasks: regular expressions, command-line arguments, environment
variables and file handling.

  1. Text pattern extractor            6. File search utility
  2. Input format validator            7. Log analyzer
  3. Text cleaner                      8. Secret configuration checker
  4. Command-line calculator           9. Duplicate word detector
  5. Environment-based settings       10. Mini command-line text inspector

HOW TO RUN
  python practice.py                           -> menu with all ten tasks
  python practice.py calculator 10 5 add       -> Task 4 straight from the command line
  python practice.py settings                  -> Task 5
  python practice.py search FILE TERM [-r] [-i]-> Task 6
  python practice.py logs FILE [--only LEVEL]  -> Task 7
  python practice.py secrets                   -> Task 8
  python practice.py inspect FILE              -> Task 10

  If you copy this file to calculator.py, file_search.py, log_analyzer.py or
  text_inspector.py, that copy runs the matching task directly, so
  `python calculator.py 10 5 add` works exactly as in the task description.

EXIT CODES (used by the command-line tasks)
  0  success
  1  the tool ran, but its check failed (no matching lines, missing settings)
  2  usage error (wrong number or form of arguments)
  3  bad input (invalid number, invalid setting, unreadable file, invalid regex)
  4  the calculation cannot be done (division by zero)

Sample files for Tasks 6, 7 and 10 are created in a "practice_files" folder
next to this script the first time they are needed. Needs Python 3.8 or newer.
"""

import os
import re
import shlex
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

# ======================================================================
#  SHARED CONSTANTS AND HELPERS
# ======================================================================
EXIT_OK, EXIT_CHECK_FAILED, EXIT_USAGE, EXIT_BAD_INPUT, EXIT_MATH = 0, 1, 2, 3, 4

SAMPLE_DIR = Path(__file__).resolve().parent / "practice_files"
SAMPLE_TEXT_FILE = SAMPLE_DIR / "sample_text.txt"
SAMPLE_LOG_FILE = SAMPLE_DIR / "sample_app.log"

SAMPLE_TEXT = (
    "Dr. Alice Johnson joined Acme Corporation on 12 March 2019 and now manages 45 engineers. "
    "You can reach her at alice.johnson@acme-corp.com or support@example.org. "
    "Her team shipped 3 major releases and fixed 128 bugs, which was an extraordinary achievement. "
    "Last winter the temperature fell to -7 degrees, and version 3.14 was announced. "
    "Contact Bob at bob_smith99@mail.co.in about order 5550123."
)

SAMPLE_FILE_TEXT = """Python makes text processing easy.
Contact the team: support@example.com or sales@example.org.
We processed 1200 records in 35 seconds, then 87 more.
python is popular, and Python is powerful; everyone says python is easy!
Order numbers: 1001, 1002 and 1003.
"""

SAMPLE_LOG_TEXT = """2026-12-20 09:00:01 INFO Application started
2026-12-20 09:00:03 INFO Connected to database
2026-12-20 09:05:17 WARNING Disk usage at 85 percent
2026-12-20 09:10:42 ERROR Payment service timeout
2026-12-20 09:10:50 INFO Retrying payment request
2026-12-20 09:11:02 ERROR Payment service timeout
this line is not a normal log entry
2026-12-20 09:30:00 WARNING Slow response from search service
2026-12-20 09:45:12 INFO User login: user_id=42
2026-12-20 10:02:09 ERROR Failed to send email to user_id=42
2026-12-20 10:15:30 INFO Nightly backup completed
"""


def eprint(*items):
    """Print an error message to stderr (so it never mixes with normal output)."""
    print(*items, file=sys.stderr)


def ensure_samples():
    """Create the sample files once; never overwrite files you edited."""
    SAMPLE_DIR.mkdir(exist_ok=True)
    for path, content in ((SAMPLE_TEXT_FILE, SAMPLE_FILE_TEXT), (SAMPLE_LOG_FILE, SAMPLE_LOG_TEXT)):
        if not path.exists():
            path.write_text(content, encoding="utf-8")


def format_number(value):
    """Show whole numbers without '.0' and long decimals with 10 significant digits."""
    if isinstance(value, int):
        return str(value)
    if value == value and abs(value) != float("inf") and value == int(value) and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.10g}"


# Email-like text: used by Tasks 1, 2 and 10.
EMAIL_PATTERN = r"""
    [A-Za-z0-9._%+-]+        # local part: letters, digits and . _ % + -
    @                        # the @ separator
    [A-Za-z0-9-]+            # first domain label, e.g. 'example'
    (?:\.[A-Za-z0-9-]+)*     # optional further labels, e.g. '.co'
    \.[A-Za-z]{2,}           # final dot and a top-level domain of 2+ letters, e.g. '.com'
"""
EMAIL_RE = re.compile(EMAIL_PATTERN, re.VERBOSE)


def read_text_file(path):
    """Read a whole text file; returns (text, None) or (None, error message)."""
    try:
        return path.read_text(encoding="utf-8", errors="replace"), None
    except FileNotFoundError:
        return None, f"File not found: {path}"
    except IsADirectoryError:
        return None, f"Not a file (it is a folder): {path}"
    except PermissionError:
        return None, f"Permission denied: {path}"
    except OSError as err:
        return None, f"Cannot read {path}: {err.strerror or err}"


def run_cli_task(main_function, default_args, hint):
    """Menu helper: run a command-line style task again and again with typed arguments."""
    print(hint)
    print("Press Enter to use the default arguments, type your own, or q to go back.")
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
            # Windows-style splitting keeps the quote characters, so remove surrounding quotes ourselves.
            args = [a[1:-1] if len(a) >= 2 and a[0] == a[-1] and a[0] in "\"'" else a for a in args]
        first = False
        code = main_function(args)
        print(f"[exit code {code}]\n")


# ======================================================================
#  TASK 1 - TEXT PATTERN EXTRACTOR
# ======================================================================
# Integers such as 45, 2019 or -7. The lookarounds keep out pieces of other tokens:
#   (?<![\w.])   not directly after a letter, digit, underscore or dot (skips 'abc123' and the '14' of 3.14)
#   -?\d+        an optional minus sign followed by one or more digits
#   (?![\w]|\.\d) not directly before a word character or '.digit' (skips '12abc' and the '3' of 3.14)
INTEGER_RE = re.compile(r"(?<![\w.])-?\d+(?!\w|\.\d)")

# Capitalised words: one uppercase letter followed by letters or apostrophes ('Alice', 'Acme').
# \b makes sure we start at the beginning of a word.
CAPITALISED_RE = re.compile(r"\b[A-Z][A-Za-z']*\b")

# Long words: eight or more letters in a row, as whole words ('extraordinary', 'engineers').
LONG_WORD_RE = re.compile(r"\b[A-Za-z]{8,}\b")


def extract_patterns(text):
    """Return the four kinds of matches found in `text` as a dictionary of lists."""
    emails = EMAIL_RE.findall(text)
    # Remove the e-mail addresses first so their pieces ('alice', 'example', 'com') are not
    # reported again as numbers, capitalised words or long words.
    without_emails = EMAIL_RE.sub(" ", text)
    return {
        "Integers": [int(n) for n in INTEGER_RE.findall(without_emails)],
        "Capitalised words": CAPITALISED_RE.findall(without_emails),
        "Email-like strings": emails,
        "Words with 8+ letters": LONG_WORD_RE.findall(without_emails),
    }


def task1():
    text = input("Type or paste a paragraph (Enter = sample):\n> ").strip() or SAMPLE_TEXT
    print("\nText:", text, "\n")
    for label, matches in extract_patterns(text).items():
        print(f"{label} ({len(matches)}): {matches if matches else 'none found'}")


# ======================================================================
#  TASK 2 - INPUT FORMAT VALIDATOR
# ======================================================================
# fullmatch() requires the WHOLE string to fit the pattern (no leftover characters).
# [0-9] is used instead of \d because \d also accepts digits from other alphabets.
CONTACT_RE = re.compile(r"[0-9]{10}")                                    # exactly ten digits
EMAIL_FORMAT_RE = EMAIL_RE                                              # same basic e-mail shape as Task 1
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")                      # YYYY-MM-DD shape only
USERNAME_RE = re.compile(r"[A-Za-z0-9_]{5,15}")                          # letters, digits, underscore; 5-15 long


def validate_contact(value):
    if CONTACT_RE.fullmatch(value):
        return True, "valid ten-digit contact number"
    return False, "must be exactly 10 digits (0-9), no spaces or symbols"


def validate_email(value):
    if EMAIL_FORMAT_RE.fullmatch(value):
        return True, "valid basic e-mail format"
    return False, "expected something like name@example.com"


def validate_date(value):
    if not DATE_RE.fullmatch(value):
        return False, "must look like YYYY-MM-DD (four digits, two digits, two digits)"
    try:
        datetime.strptime(value, "%Y-%m-%d")          # the shape is right; is it a real calendar date?
    except ValueError as err:
        return False, f"correct shape but not a real calendar date ({err})"
    return True, "valid calendar date"


def validate_username(value):
    if USERNAME_RE.fullmatch(value):
        return True, "valid username"
    if len(value) < 5 or len(value) > 15:
        return False, f"length must be 5 to 15 characters (yours is {len(value)})"
    return False, "only letters, digits and underscores are allowed"


VALIDATORS = {
    "1": ("Ten-digit contact number", validate_contact),
    "2": ("Email-like address", validate_email),
    "3": ("Date (YYYY-MM-DD)", validate_date),
    "4": ("Username (5-15 letters, digits, _)", validate_username),
}

VALIDATOR_EXAMPLES = [
    ("1", "9876543210"), ("1", "98765-43210"), ("1", "12345"),
    ("2", "asha.rao@example.com"), ("2", "asha@@example"), ("2", "no-at-sign.com"),
    ("3", "2026-12-20"), ("3", "2026-02-30"), ("3", "2026-2-3"),
    ("4", "python_dev1"), ("4", "abc"), ("4", "bad name!"),
]


def task2():
    while True:
        print("\nValidate which input?")
        for key, (label, _) in VALIDATORS.items():
            print(f"  {key}. {label}")
        print("  5. Run built-in examples\n  0. Back")
        choice = input("Choice: ").strip()
        if choice == "0":
            return
        if choice == "5":
            for key, value in VALIDATOR_EXAMPLES:
                label, validator = VALIDATORS[key]
                ok, message = validator(value)
                print(f"  {'OK  ' if ok else 'FAIL'} {label:<36}{value!r:<24}{message}")
        elif choice in VALIDATORS:
            label, validator = VALIDATORS[choice]
            value = input(f"{label}: ").strip()
            ok, message = validator(value)
            print(f"  {'VALID' if ok else 'INVALID'}: {message}")
        else:
            print("  Invalid choice.")


# ======================================================================
#  TASK 3 - TEXT CLEANER
# ======================================================================
MESSY_SAMPLE = "   Hello   world!!!   This   is\ta   messy ## text   with #hashtags, $symbols  &  odd ~ marks!!   Wow!!!!!   "
DEFAULT_REMOVE = "#$%^&*~`|<>"


def clean_text(text, remove_chars=DEFAULT_REMOVE):
    """Return the list of (step name, text after that step); the last entry is the final result."""
    steps = [("Original", text)]
    # 1) Delete the chosen punctuation. re.escape() makes characters like ^ and ] safe inside [...].
    if remove_chars:
        text = re.sub("[" + re.escape(remove_chars) + "]", "", text)
    steps.append((f"Remove punctuation {remove_chars!r}", text))
    # 2) \s+ matches any run of spaces, tabs or newlines; replace each run by ONE space.
    #    Done after step 1 because removing a symbol can leave two spaces side by side.
    text = re.sub(r"\s+", " ", text)
    steps.append(("Collapse repeated whitespace", text))
    # 3) !{2,} matches two or more exclamation marks in a row; replace them by one.
    text = re.sub(r"!{2,}", "!", text)
    steps.append(("Shorten repeated '!'", text))
    # 4) Finally trim the spaces at both ends (^\s+ at the start, \s+$ at the end).
    text = re.sub(r"^\s+|\s+$", "", text)
    steps.append(("Trim leading/trailing whitespace", text))
    return steps


def task3():
    text = input("Type a messy paragraph (Enter = sample):\n> ") or MESSY_SAMPLE
    remove = input(f"Punctuation to remove (Enter = {DEFAULT_REMOVE}): ")
    remove = remove if remove.strip() else DEFAULT_REMOVE
    print()
    for name, result in clean_text(text, remove.replace(" ", "")):
        print(f"{name:<36}|{result}|")
    print("\nCleaned result:", clean_text(text, remove.replace(" ", ""))[-1][1])


# ======================================================================
#  TASK 4 - COMMAND-LINE CALCULATOR
# ======================================================================
OPERATIONS = {
    "add": ("+", lambda a, b: a + b),
    "subtract": ("-", lambda a, b: a - b),
    "multiply": ("*", lambda a, b: a * b),
    "divide": ("/", lambda a, b: a / b),
}


def parse_number(text):
    """Convert text to int or float; reject nan and inf. Raises ValueError."""
    try:
        return int(text)
    except ValueError:
        pass
    value = float(text)
    if value != value or value in (float("inf"), float("-inf")):
        raise ValueError("not a finite number")
    return value


def calculator_main(argv):
    """argv = [number1, number2, operation]. Returns an exit code."""
    usage = "Usage: calculator.py <number1> <number2> <add|subtract|multiply|divide>"
    if len(argv) != 3:
        eprint(f"Error: expected 3 arguments but got {len(argv)}.")
        eprint(usage)
        return EXIT_USAGE
    first_text, second_text, operation = argv[0], argv[1], argv[2].lower()
    if operation not in OPERATIONS:
        eprint(f"Error: unknown operation '{argv[2]}'. Choose one of: {', '.join(OPERATIONS)}.")
        return EXIT_USAGE
    try:
        first, second = parse_number(first_text), parse_number(second_text)
    except ValueError:
        bad = first_text if not _is_number(first_text) else second_text
        eprint(f"Error: '{bad}' is not a valid number.")
        return EXIT_BAD_INPUT
    symbol, function = OPERATIONS[operation]
    try:
        result = function(first, second)
    except ZeroDivisionError:
        eprint("Error: division by zero is not allowed.")
        return EXIT_MATH
    print(f"{format_number(first)} {symbol} {format_number(second)} = {format_number(result)}")
    return EXIT_OK


def _is_number(text):
    try:
        parse_number(text)
        return True
    except ValueError:
        return False


def task4():
    run_cli_task(calculator_main, ["10", "5", "add"],
                 "Command-line calculator. Arguments: <number1> <number2> <add|subtract|multiply|divide>\n"
                 "Try: 10 5 divide | 10 0 divide | ten 5 add | 10 5 | 10 5 power")


# ======================================================================
#  TASK 5 - ENVIRONMENT-BASED APPLICATION SETTINGS
# ======================================================================
TRUE_WORDS = {"1", "true", "yes", "on"}
FALSE_WORDS = {"0", "false", "no", "off"}
VALID_ENVIRONMENTS = {"development", "testing", "staging", "production"}


def parse_bool(text):
    """Explicit boolean parsing. bool('false') would be True, so never use bool() on text."""
    word = text.strip().lower()
    if word in TRUE_WORDS:
        return True
    if word in FALSE_WORDS:
        return False
    raise ValueError(f"'{text}' is not a boolean (use true/false, yes/no, on/off or 1/0)")


def parse_port(text):
    try:
        port = int(text)
    except ValueError:
        raise ValueError(f"'{text}' is not a whole number") from None
    if not 1 <= port <= 65535:
        raise ValueError(f"{port} is outside the valid port range 1-65535")
    return port


def load_settings(environ):
    """Read settings from `environ` (a dict-like). Returns (settings, list_of_problems)."""
    problems = []
    settings = {
        "APP_NAME": environ.get("APP_NAME", "").strip() or "MyApp",            # default
        "APP_ENV": (environ.get("APP_ENV", "").strip() or "development").lower(),
        "APP_PORT": 8000,
        "DEBUG": False,                                                          # safe default: off
    }
    if settings["APP_ENV"] not in VALID_ENVIRONMENTS:
        problems.append(f"APP_ENV: '{settings['APP_ENV']}' is not one of {sorted(VALID_ENVIRONMENTS)}")
    for name, parser in (("APP_PORT", parse_port), ("DEBUG", parse_bool)):
        raw = environ.get(name, "").strip()
        if raw:                                                                  # only parse what was provided
            try:
                settings[name] = parser(raw)
            except ValueError as err:
                problems.append(f"{name}: {err}")
    if settings["APP_ENV"] == "production" and settings["DEBUG"]:
        problems.append("DEBUG is on in production, which is unsafe")
    return settings, problems


def print_settings_summary(environ, label):
    settings, problems = load_settings(environ)
    print(f"\n--- {label} ---")
    for name in ("APP_NAME", "APP_ENV", "APP_PORT", "DEBUG"):
        provided = "from environment" if environ.get(name, "").strip() else "default"
        print(f"  {name:<9}= {settings[name]!r:<14}({provided})")
    # Secrets are reported only as present/absent. Their values are never printed.
    print(f"  APP_SECRET_KEY: {'set (value hidden)' if environ.get('APP_SECRET_KEY') else 'not set'}")
    for problem in problems:
        eprint(f"  PROBLEM: {problem}")
    return EXIT_BAD_INPUT if problems else EXIT_OK


def settings_main(argv=None, environ=None):
    return print_settings_summary(os.environ if environ is None else environ, "Current environment")


def task5():
    print("Reads APP_NAME, APP_ENV, APP_PORT and DEBUG (all optional, with defaults).")
    code = settings_main()
    print(f"[exit code {code}]")
    demos = [
        ("Demo: valid custom values", {"APP_NAME": "Shop", "APP_ENV": "Staging", "APP_PORT": "8080",
                                       "DEBUG": "yes", "APP_SECRET_KEY": "dummy-not-real"}),
        ("Demo: invalid values", {"APP_PORT": "eighty", "DEBUG": "maybe", "APP_ENV": "prod"}),
        ("Demo: port out of range, debug in production", {"APP_PORT": "70000", "APP_ENV": "production", "DEBUG": "1"}),
    ]
    for label, fake_environment in demos:
        print(f"[exit code {print_settings_summary(fake_environment, label)}]")
    print("\nTo try your own values in PowerShell:  $env:APP_PORT = '9000'; python practice.py settings")
    print("In bash/zsh:                           APP_PORT=9000 python practice.py settings")


# ======================================================================
#  TASK 6 - FILE SEARCH UTILITY
# ======================================================================
def search_main(argv):
    """argv = [file, term, optional -r/--regex, optional -i/--ignore-case]."""
    usage = "Usage: search FILE TERM [-r|--regex] [-i|--ignore-case]"
    positional, use_regex, ignore_case, options_ended = [], False, False, False
    for arg in argv:
        if options_ended or not arg.startswith("-") or arg == "-":
            positional.append(arg)
        elif arg == "--":
            options_ended = True
        elif arg in ("-r", "--regex"):
            use_regex = True
        elif arg in ("-i", "--ignore-case"):
            ignore_case = True
        else:
            eprint(f"Error: unknown option '{arg}'.")
            eprint(usage)
            return EXIT_USAGE
    if len(positional) != 2:
        eprint(f"Error: expected a filename and a search term but got {len(positional)} argument(s).")
        eprint(usage)
        return EXIT_USAGE
    filename, term = positional
    if not term:
        eprint("Error: the search term cannot be empty.")
        return EXIT_USAGE

    # A plain search is just a regex made from the escaped text, so one loop handles both modes.
    try:
        pattern = re.compile(term if use_regex else re.escape(term), re.IGNORECASE if ignore_case else 0)
    except re.error as err:
        eprint(f"Error: invalid regular expression {term!r}: {err}")
        return EXIT_BAD_INPUT

    path = Path(filename)
    matches = total_lines = 0
    try:
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            for number, line in enumerate(handle, start=1):
                total_lines = number
                if pattern.search(line):
                    matches += 1
                    print(f"{number:>5}: {line.rstrip()}")
    except FileNotFoundError:
        eprint(f"Error: file not found: {path}")
        return EXIT_BAD_INPUT
    except IsADirectoryError:
        eprint(f"Error: {path} is a folder, not a file.")
        return EXIT_BAD_INPUT
    except PermissionError:
        eprint(f"Error: permission denied: {path}")
        return EXIT_BAD_INPUT
    except OSError as err:
        eprint(f"Error: cannot read {path}: {err.strerror or err}")
        return EXIT_BAD_INPUT

    mode = "regex" if use_regex else "text"
    print(f"\n{matches} matching line(s) out of {total_lines} ({mode} search for {term!r}"
          f"{', ignoring case' if ignore_case else ''}).")
    return EXIT_OK if matches else EXIT_CHECK_FAILED


def task6():
    ensure_samples()
    run_cli_task(search_main, [str(SAMPLE_TEXT_FILE), "python", "-i"],
                 "File search. Arguments: FILE TERM [-r | --regex] [-i | --ignore-case]\n"
                 "Try: <file> \"[0-9]{4}\" -r | <file> \"(unclosed\" -r | missing.txt python")


# ======================================================================
#  TASK 7 - LOG ANALYZER
# ======================================================================
# One compiled pattern for the whole log format:  2026-12-20 09:00:01 INFO message text
LOG_LINE_RE = re.compile(
    r"^(?P<time>\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2})"   # timestamp
    r"\s+(?P<level>INFO|WARNING|ERROR)\b"                    # the level we count
    r"[:\s-]*(?P<message>.*)$"                               # the rest of the line is the message
)
LOG_LEVELS = ("INFO", "WARNING", "ERROR")
MAX_SHOWN = 15


def log_main(argv):
    """argv = [file, optional --only LEVEL]."""
    usage = "Usage: logs FILE [--only INFO|WARNING|ERROR]"
    positional, only, index = [], None, 0
    while index < len(argv):
        arg = argv[index]
        if arg == "--only":
            if index + 1 >= len(argv):
                eprint("Error: --only needs a level.")
                eprint(usage)
                return EXIT_USAGE
            only = argv[index + 1].upper()
            index += 1
            if only not in LOG_LEVELS:
                eprint(f"Error: unknown level '{argv[index]}'. Choose from {', '.join(LOG_LEVELS)}.")
                return EXIT_USAGE
        elif arg.startswith("-"):
            eprint(f"Error: unknown option '{arg}'.")
            eprint(usage)
            return EXIT_USAGE
        else:
            positional.append(arg)
        index += 1
    if len(positional) != 1:
        eprint(f"Error: expected exactly one log file but got {len(positional)}.")
        eprint(usage)
        return EXIT_USAGE

    path = Path(positional[0])
    counts = Counter()
    entries = {level: [] for level in LOG_LEVELS}
    unrecognised, first_time, last_time = 0, None, None
    try:
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            for number, line in enumerate(handle, start=1):
                if not line.strip():
                    continue
                match = LOG_LINE_RE.match(line)
                if not match:
                    unrecognised += 1
                    continue
                level = match["level"]
                counts[level] += 1
                entries[level].append((number, match["time"], match["message"].strip()))
                first_time = first_time or match["time"]
                last_time = match["time"]
    except FileNotFoundError:
        eprint(f"Error: file not found: {path}")
        return EXIT_BAD_INPUT
    except (IsADirectoryError, PermissionError, OSError) as err:
        eprint(f"Error: cannot read {path}: {getattr(err, 'strerror', None) or err}")
        return EXIT_BAD_INPUT

    for level in LOG_LEVELS:
        if only and level != only:
            continue
        print(f"\n{level} messages ({counts[level]})")
        for number, timestamp, message in entries[level][:MAX_SHOWN]:
            print(f"  line {number:>3}  {timestamp}  {message}")
        if counts[level] > MAX_SHOWN:
            print(f"  ... and {counts[level] - MAX_SHOWN} more")

    recognised = sum(counts.values())
    print("\nSummary")
    for level in LOG_LEVELS:
        share = counts[level] / recognised if recognised else 0
        print(f"  {level:<8}{counts[level]:>5}  {share:>6.1%}")
    print(f"  {'Total':<8}{recognised:>5}   (lines not in log format: {unrecognised})")
    if first_time:
        print(f"  Time span: {first_time}  ->  {last_time}")
    repeated = Counter(message for _, _, message in entries["ERROR"]).most_common(1)
    if repeated and repeated[0][1] > 1:
        print(f"  Most repeated error: {repeated[0][0]!r} ({repeated[0][1]} times)")
    return EXIT_OK


def task7():
    ensure_samples()
    run_cli_task(log_main, [str(SAMPLE_LOG_FILE)],
                 "Log analyzer. Arguments: FILE [--only INFO|WARNING|ERROR]\n"
                 "Try: <file> --only ERROR | missing.log")


# ======================================================================
#  TASK 8 - SECRET CONFIGURATION CHECKER
# ======================================================================
REQUIRED_SETTINGS = ("DB_HOST", "DB_NAME", "DB_PASSWORD")


def find_missing(environ, names=REQUIRED_SETTINGS):
    """Names that are absent or empty. Only names are returned, never values."""
    return [name for name in names if not environ.get(name, "").strip()]


def check_configuration(environ, label):
    print(f"\n--- {label} ---")
    missing = find_missing(environ)
    for name in REQUIRED_SETTINGS:
        print(f"  {name:<12}{'MISSING' if name in missing else 'present'}")      # status only, no values
    if missing:
        eprint(f"  Missing required settings: {', '.join(missing)}")
        return EXIT_CHECK_FAILED
    print("  All required settings are present.")
    return EXIT_OK


def secrets_main(argv=None, environ=None):
    return check_configuration(os.environ if environ is None else environ, "Current environment")


def task8():
    print(f"Required variables: {', '.join(REQUIRED_SETTINGS)}  (values are never printed)")
    print(f"[exit code {secrets_main()}]")
    placeholder = "placeholder-not-a-real-value"
    demos = [
        ("Demo: everything set (fake placeholders)", {name: placeholder for name in REQUIRED_SETTINGS}),
        ("Demo: password missing", {"DB_HOST": placeholder, "DB_NAME": placeholder}),
        ("Demo: empty and missing values", {"DB_HOST": "   ", "DB_NAME": placeholder}),
    ]
    for label, fake_environment in demos:
        print(f"[exit code {check_configuration(fake_environment, label)}]")
    print("\nIn PowerShell set a value for this session only:  $env:DB_HOST = 'localhost'")
    print("Real credentials belong in the environment or a secrets manager, never in your code.")


# ======================================================================
#  TASK 9 - DUPLICATE WORD DETECTOR
# ======================================================================
# Words: letters or digits, optionally joined by one apostrophe ("don't"). Applied to lower-cased text.
WORD_FINDER = re.compile(r"[a-z0-9]+(?:'[a-z0-9]+)?")


def find_duplicate_words(sentence):
    """Return {word: [positions]} for words used more than once (case ignored)."""
    words = WORD_FINDER.findall(sentence.lower().replace("\u2019", "'"))
    counts = Counter(words)
    positions = {}
    for index, word in enumerate(words, start=1):
        if counts[word] > 1:
            positions.setdefault(word, []).append(index)
    return counts, positions


def task9():
    sentence = input("Type a sentence (Enter = 'Python is easy and Python is powerful'):\n> ").strip()
    sentence = sentence or "Python is easy and Python is powerful"
    counts, positions = find_duplicate_words(sentence)
    print(f"\nSentence: {sentence}")
    print(f"Words: {sum(counts.values())} | distinct: {len(counts)}")
    if not positions:
        print("No word appears more than once.")
        return
    print("Duplicate words:")
    for word in sorted(positions, key=lambda w: (-counts[w], w)):
        print(f"  {word:<12}{counts[word]} times  (word positions {positions[word]})")


# ======================================================================
#  TASK 10 - MINI COMMAND-LINE TEXT INSPECTOR
# ======================================================================
INSPECT_WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")   # words made of letters (and one inner apostrophe)
NUMBER_SEQUENCE_RE = re.compile(r"\d+")                      # any run of digits


def inspect_text(text):
    """Return the statistics for `text` as a dictionary."""
    emails = EMAIL_RE.findall(text)
    # Remove e-mail addresses first so 'user123@mail.com' does not add a number and three words.
    without_emails = EMAIL_RE.sub(" ", text).replace("\u2019", "'")
    words = [w.lower() for w in INSPECT_WORD_RE.findall(without_emails)]
    return {
        "lines": len(text.splitlines()),
        "words": len(words),
        "numbers": len(NUMBER_SEQUENCE_RE.findall(without_emails)),
        "emails": len(emails),
        "top_words": sorted(Counter(words).items(), key=lambda pair: (-pair[1], pair[0]))[:5],
    }


def inspector_main(argv):
    """argv = [file]. Returns an exit code."""
    if len(argv) != 1:
        eprint(f"Error: expected exactly one file but got {len(argv)} argument(s).")
        eprint("Usage: text_inspector.py FILE")
        return EXIT_USAGE
    path = Path(argv[0])
    text, error = read_text_file(path)
    if error:
        eprint("Error:", error)
        return EXIT_BAD_INPUT
    report = inspect_text(text)
    print(f"File           : {path.name}")
    print(f"Lines          : {report['lines']}")
    print(f"Words          : {report['words']}")
    print(f"Numeric runs   : {report['numbers']}")
    print(f"Email-like     : {report['emails']}")
    print("Top 5 words    :" + ("" if report["top_words"] else " none"))
    for rank, (word, count) in enumerate(report["top_words"], start=1):
        print(f"  {rank}. {word:<14}{count}")
    return EXIT_OK


def task10():
    ensure_samples()
    run_cli_task(inspector_main, [str(SAMPLE_TEXT_FILE)],
                 "Text inspector. Arguments: FILE\nTry: missing.txt | (no arguments)")


# ======================================================================
#  MENU AND COMMAND-LINE DISPATCH
# ======================================================================
TASKS = {
    1: ("Text pattern extractor", task1),
    2: ("Input format validator", task2),
    3: ("Text cleaner", task3),
    4: ("Command-line calculator", task4),
    5: ("Environment-based settings", task5),
    6: ("File search utility", task6),
    7: ("Log analyzer", task7),
    8: ("Secret configuration checker", task8),
    9: ("Duplicate word detector", task9),
    10: ("Mini text inspector", task10),
}

# `python practice.py <command> ...` runs these straight from the command line.
COMMANDS = {
    "calculator": calculator_main,
    "settings": settings_main,
    "search": search_main,
    "logs": log_main,
    "secrets": secrets_main,
    "inspect": inspector_main,
}

# If this file is copied to one of these names, it behaves as that tool.
STANDALONE_NAMES = {
    "calculator": calculator_main,
    "file_search": search_main,
    "log_analyzer": log_main,
    "text_inspector": inspector_main,
}


def show_menu():
    print("\n" + "=" * 54)
    print("        Part G - Practical Tasks (practice.py)")
    print("=" * 54)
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
            print("Please enter a number from 1 to 10.")
            continue
        number = int(choice)
        print(f"\n--- Task {number}: {TASKS[number][0]} ---")
        try:
            TASKS[number][1]()
        except (KeyboardInterrupt, EOFError):
            print("\n(Task cancelled.)")


def entry_point(argv):
    """Decide what to run from the script name and arguments; returns an exit code."""
    script = Path(argv[0]).stem.lower() if argv else "practice"
    arguments = argv[1:]
    if script in STANDALONE_NAMES:
        return STANDALONE_NAMES[script](arguments)
    if not arguments:
        return menu()
    command = arguments[0].lower()
    if command in COMMANDS:
        return COMMANDS[command](arguments[1:])
    eprint(f"Unknown command '{arguments[0]}'. Available: {', '.join(COMMANDS)} (or no arguments for the menu).")
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(entry_point(sys.argv))