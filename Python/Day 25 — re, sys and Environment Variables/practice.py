"""

60 practice questions on regular expressions, the sys module, environment
variables and small command-line tools, with test cases.

  A. Regular expressions        (Q1-30)
  B. sys and command-line       (Q31-42)
  C. Environment variables      (Q43-54)
  D. Integrated practice        (Q55-60)
"""

import contextlib
import io
import os
import platform
import re
import shlex
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A. Regular expressions", 1, 30),
    ("B. sys and command-line programs", 31, 42),
    ("C. Environment variables", 43, 54),
    ("D. Integrated practice", 55, 60),
]


def question(number, title):
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  SHARED HELPERS
# ======================================================================
EXIT_OK, EXIT_FAILED, EXIT_USAGE, EXIT_BAD_INPUT, EXIT_MATH = 0, 1, 2, 3, 4
OUT = Path(__file__).resolve().parent / "regex_practice_files"

EMAIL_PATTERN = r"""
    [A-Za-z0-9._%+-]+        # local part
    @
    [A-Za-z0-9-]+            # first domain label
    (?:\.[A-Za-z0-9-]+)*     # optional extra labels
    \.[A-Za-z]{2,}           # final dot + top-level domain
"""
EMAIL_RE = re.compile(EMAIL_PATTERN, re.VERBOSE)


def eprint(*items):
    print(*items, file=sys.stderr)


def show(label, value):
    print(f"{label:<28}{' ' if len(str(label)) >= 28 else ''}{value}")


def format_number(value):
    if isinstance(value, int):
        return str(value)
    if value == value and abs(value) != float("inf") and value == int(value) and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.10g}"


def run_cli_task(main_function, default_args, hint):
    """Menu helper: run a command-line tool again and again with typed arguments."""
    print(hint)
    print("Press Enter for the default arguments, type your own, or q to go back.")
    print("Default:", " ".join(shlex.quote(a) for a in default_args) or "(none)")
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


def ensure_samples():
    OUT.mkdir(exist_ok=True)
    samples = {
        "sample_text.txt": SAMPLE_FILE_TEXT,
        "sample_app.log": SAMPLE_LOG_TEXT,
    }
    for name, content in samples.items():
        path = OUT / name
        if not path.exists():
            path.write_text(content, encoding="utf-8")
    return OUT / "sample_text.txt", OUT / "sample_app.log"


SAMPLE_FILE_TEXT = """Python makes text processing easy.
Contact the team: support@example.com or sales@example.org.
We processed 1200 records in 35 seconds, then 87 more.
python is popular, and Python is powerful; everyone says python is easy!
Order numbers: 1001, 1002 and 1003.
"""

SAMPLE_LOG_TEXT = """2026-12-20 09:00:01 INFO Application started
2026-12-20 09:00:03 DEBUG Loading configuration
2026-12-20 09:05:17 WARNING Disk usage at 85 percent
2026-12-20 09:10:42 ERROR Payment service timeout
2026-12-20 09:10:50 INFO Retrying payment request
2026-12-20 09:11:02 ERROR Payment service timeout
this line has no level
2026-12-20 09:30:00 WARNING Slow response from search service
2026-12-20 09:45:12 INFO User login succeeded
2026-12-20 10:15:30 CRITICAL Database connection lost
"""

# ======================================================================
#  A. REGULAR EXPRESSIONS
# ======================================================================
# Note on [0-9] versus \d: \d also matches digits of other alphabets, so [0-9] is stricter.


def digit_sequences(text):
    return re.findall(r"[0-9]+", text)                                   # one or more digits in a row


@question(1, "Extract all digit sequences")
def q1():
    text = "Call 555 now, or 1234 later; room 7B costs 99 rupees."
    show("Text:", text)
    show("Digit sequences:", digit_sequences(text))


def lowercase_words(text):
    # \b = word edge; [a-z]+ = only lowercase letters; so 'Hello', '123abc' and 'foo_bar' do not qualify.
    return re.findall(r"\b[a-z]+\b", text)


@question(2, "Words made only of lowercase letters")
def q2():
    text = "Hello world 123abc foo_bar x don't"
    show("Text:", text)
    show("Lowercase-only words:", lowercase_words(text))
    print("Note: the apostrophe counts as a word edge, so \"don't\" yields 'don' and 't'.")


def vowel_words(text):
    return re.findall(r"\b[aeiouAEIOU][A-Za-z]*\b", text)               # starts with a vowel, then letters


@question(3, "Words that begin with a vowel")
def q3():
    text = "An apple a day, an orange and every umbrella"
    show("Text:", text)
    show("Vowel-initial words:", vowel_words(text))


def ing_words(text):
    return re.findall(r"\b[A-Za-z]+ing\b", text)                         # at least one letter before 'ing'


@question(4, "Words ending in 'ing'")
def q4():
    text = "Running and jumping, the king was singing; ing alone is not a word"
    show("Text:", text)
    show("'ing' words:", ing_words(text))


def four_digit_years(text):
    return re.findall(r"\b(?:19|20)[0-9]{2}\b", text)                    # 1900-2099, as a whole number


@question(5, "Four-digit years")
def q5():
    text = "Born in 1987, moved in 2015, retire by 2049. Not 12345, 1850 or 3025."
    show("Text:", text)
    show("Years 1900-2099:", four_digit_years(text))


def find_whole_word(text, word):
    """Return (start, end) spans of `word` as a whole word only."""
    return [m.span() for m in re.finditer(rf"\b{re.escape(word)}\b", text)]


@question(6, "A whole word, not part of a larger word")
def q6():
    text = "cat concatenate cat. category bobcat cat's"
    show("Text:", text)
    show("Spans of 'cat':", find_whole_word(text, "cat"))
    show("Naive text.count('cat'):", text.count("cat"))


def collapse_whitespace(text):
    return re.sub(r"\s+", " ", text)                                     # any run of spaces/tabs/newlines -> one space


@question(7, "Collapse whitespace")
def q7():
    text = "a   b\t\tc \n\n d"
    show("Before:", repr(text))
    show("After:", repr(collapse_whitespace(text)))


def remove_digits(text):
    return re.sub(r"[0-9]", "", text)


@question(8, "Remove all digits")
def q8():
    text = "a1b22c333 room 404"
    show("Before:", text)
    show("After:", remove_digits(text))


def shout_python(text):
    return re.sub(r"python", "PYTHON", text, flags=re.IGNORECASE)


@question(9, "Replace 'Python' ignoring case")
def q9():
    text = "Python, python and PYTHON; also pythons"
    show("Before:", text)
    show("After:", shout_python(text))


def split_fields(text):
    return [part for part in re.split(r"[,;\s]+", text) if part]         # drop empty strings from edge delimiters


@question(10, "Split on commas, semicolons or whitespace")
def q10():
    text = "  red, green;blue   yellow,,pink;  "
    show("Text:", repr(text))
    show("Fields:", split_fields(text))


USERNAME_RE = re.compile(r"[A-Za-z0-9_]{5,15}")
SIX_DIGITS_RE = re.compile(r"[0-9]{6}")


def is_valid_username(text):
    return USERNAME_RE.fullmatch(text) is not None                       # fullmatch: the WHOLE string must fit


def is_six_digits(text):
    return SIX_DIGITS_RE.fullmatch(text) is not None


@question(11, "Validate a 5-15 character username")
def q11():
    for name in ("asha_01", "abcd", "this_name_is_too_long", "bad name", "ok_user"):
        show(repr(name), is_valid_username(name))


@question(12, "Validate exactly six digits")
def q12():
    for value in ("123456", "12345", "1234567", "12a456", " 123456"):
        show(repr(value), is_six_digits(value))


def find_emails(text):
    return EMAIL_RE.findall(text)


@question(13, "Extract email-like strings")
def q13():
    text = "Write to asha.rao@example.com, sales@shop.co.in or bad@@x. Also name@host (no TLD)."
    show("Text:", text)
    show("Email-like strings:", find_emails(text))


DATE_DMY_RE = re.compile(r"\b(?:0[1-9]|[12][0-9]|3[01])-(?:0[1-9]|1[0-2])-[0-9]{4}\b")
DATE_YMD_RE = re.compile(r"\b[0-9]{4}/(?:0[1-9]|1[0-2])/(?:0[1-9]|[12][0-9]|3[01])\b")


def find_dates_dmy(text):
    return DATE_DMY_RE.findall(text)                                      # DD-MM-YYYY shape (not a calendar check)


def find_dates_ymd(text):
    return DATE_YMD_RE.findall(text)                                      # YYYY/MM/DD shape


@question(14, "Dates in DD-MM-YYYY format")
def q14():
    text = "Due 25-12-2026, then 01-01-2027; not 5-1-2026, 32-01-2026 or 25/12/2026."
    show("Text:", text)
    show("DD-MM-YYYY dates:", find_dates_dmy(text))
    print("The pattern checks the SHAPE only: 31-02-2026 would match too (use datetime to confirm a real date).")


@question(15, "Dates in YYYY/MM/DD format")
def q15():
    text = "Held on 2026/12/20 and 2027/01/05; not 2026/13/01, 26/12/20 or 2026-12-20."
    show("Text:", text)
    show("YYYY/MM/DD dates:", find_dates_ymd(text))


def repeated_words(text):
    # (\w+) captures a word; \s+ then \1 requires the SAME word again; (?:...)+ handles 3 or more repeats.
    return [m.group(1) for m in re.finditer(r"\b(\w+)(?:\s+\1\b)+", text, flags=re.IGNORECASE)]


@question(16, "Repeated adjacent words")
def q16():
    text = "This is the the best best of all. It is is a theme, not the theme theme!"
    show("Text:", text)
    show("Repeated words:", repeated_words(text))


def words_after_colon(text):
    return re.findall(r":\s*([A-Za-z]+)", text)                           # the group captures only the word


@question(17, "Words immediately after a colon")
def q17():
    text = "Note: remember this. Items: apples, pears. Time 10:30 and ratio 3:1 are ignored."
    show("Text:", text)
    show("Words after ':':", words_after_colon(text))


def bracket_contents(text):
    return re.findall(r"\[([^\]]*)\]", text)                              # [^\]]* = anything except a closing bracket


@question(18, "Text between square brackets")
def q18():
    text = "Tags: [python] [regex basics] [] and nested [a [b] c]"
    show("Text:", text)
    show("Bracket contents:", bracket_contents(text))
    print("Nested brackets are beyond a simple regex: note the last result.")


def mask_all_but_last_four(text):
    # Replace a digit only if at least four more digits follow it (separators allowed in between).
    return re.sub(r"[0-9](?=(?:\D*[0-9]){4})", "*", text)


@question(19, "Mask all but the last four digits")
def q19():
    for value in ("1234567890123456", "1234-5678-9012-3456", "1234", "12"):
        show(value, mask_all_but_last_four(value))


DATE_NAMED_RE = re.compile(r"(?P<year>[0-9]{4})-(?P<month>[0-9]{2})-(?P<day>[0-9]{2})")


def parse_date_parts(text):
    match = DATE_NAMED_RE.fullmatch(text)
    if not match:
        return None
    return {name: int(value) for name, value in match.groupdict().items()}


@question(20, "Named groups: year, month, day")
def q20():
    for value in ("2026-12-20", "20-12-2026"):
        show(value, parse_date_parts(value))
    match = DATE_NAMED_RE.search("Born on 1999-07-04.")
    show("match['year'] / ['day']:", f"{match['year']} / {match['day']}")


def compare_match_methods(pattern, text):
    """Return what search(), match() and fullmatch() find (the matched text or None)."""
    result = {}
    for name in ("search", "match", "fullmatch"):
        found = getattr(re, name)(pattern, text)
        result[name] = found.group() if found else None
    return result


@question(21, "search() vs match() vs fullmatch()")
def q21():
    text = "hello world 123"
    for pattern in (r"world", r"hello", r"hello world 123", r"[0-9]+"):
        show(f"pattern {pattern!r}:", compare_match_methods(pattern, text))
    print("search: anywhere | match: only at the start | fullmatch: the entire string")


def greedy_vs_lazy(text):
    return {"greedy <.+>": re.findall(r"<.+>", text), "lazy <.+?>": re.findall(r"<.+?>", text)}


@question(22, "Greedy vs non-greedy matching")
def q22():
    text = "<b>bold</b> and <i>italic</i>"
    show("Text:", text)
    for label, result in greedy_vs_lazy(text).items():
        show(label, result)


def numbers_with_positions(text):
    return [(m.group(), m.start(), m.end()) for m in re.finditer(r"[0-9]+", text)]


@question(23, "finditer(): numbers and positions")
def q23():
    text = "Order 66 shipped 1200 items on day 7"
    for number, start, end in numbers_with_positions(text):
        print(f"  {number:>5} at positions {start}-{end - 1} (span {start}, {end})")


DATE_VERBOSE_RE = re.compile(r"""
    ^\s*
    (?P<year>[0-9]{4})               # four-digit year
    [-/]                             # separator: dash or slash
    (?P<month>0[1-9]|1[0-2])         # month 01-12
    [-/]                             # separator
    (?P<day>0[1-9]|[12][0-9]|3[01])  # day 01-31
    \s*$
""", re.VERBOSE)


@question(24, "re.VERBOSE: a readable date pattern")
def q24():
    for value in ("2026-12-20", "2026/01/05", "2026-13-01", "20-12-2026"):
        match = DATE_VERBOSE_RE.match(value)
        show(value, match.groupdict() if match else "no match")


def numbers_before_unit(text, unit):
    """Numbers directly followed by `unit` (the unit is checked but not included in the match)."""
    return re.findall(rf"[0-9]+(?:\.[0-9]+)?(?=\s?{re.escape(unit)}\b)", text)


@question(25, "Lookahead: numbers followed by a unit")
def q25():
    text = "5 kg, 12kg, 3 lb, 2.5 kg, 40 kgs"
    show("Text:", text)
    show("Numbers before 'kg':", numbers_before_unit(text, "kg"))
    show("Numbers before 'lb':", numbers_before_unit(text, "lb"))


def amounts_after_currency(text, symbols="$€£"):
    return re.findall(rf"(?<=[{re.escape(symbols)}])[0-9]+(?:\.[0-9]{{2}})?", text)


@question(26, "Lookbehind: numbers after a currency symbol")
def q26():
    text = "Coffee $4.50, tea €3, cake £7.25, rent 900, tip $2"
    show("Text:", text)
    show("Amounts after a symbol:", amounts_after_currency(text))
    show("Only after '$':", amounts_after_currency(text, "$"))


def find_literal(text, literal):
    """Find `literal` exactly as typed: re.escape neutralises characters like + * ( ) ? ."""
    return re.findall(re.escape(literal), text)


@question(27, "re.escape() for special characters")
def q27():
    text = "Compute a+b*(c) = 5 and a.b?"
    term = "a+b*(c)"
    show("Text:", text)
    show("Unescaped pattern:", re.findall(term, text))
    show("Escaped pattern:", find_literal(text, term))
    show("Escaped 'a.b?':", find_literal(text, "a.b?"))


def word_not_followed_by_number(text, word):
    """`word` as a whole word, unless a number follows (optionally after spaces)."""
    return [m.span() for m in re.finditer(rf"\b{re.escape(word)}\b(?![ \t]*[0-9])", text)]


@question(28, "Match a word only when no digit follows")
def q28():
    text = "version 2, version, version  3.1, versions 4, VERSION"
    show("Text:", text)
    show("Spans of 'version':", word_not_followed_by_number(text, "version"))
    print("Only the bare 'version' qualifies; 'versions' is a different word.")


def findall_variants(text):
    return {
        "(\\d+)-(\\d+)": re.findall(r"([0-9]+)-([0-9]+)", text),
        "(?:\\d+)-(?:\\d+)": re.findall(r"(?:[0-9]+)-(?:[0-9]+)", text),
        "(\\d+)-\\d+": re.findall(r"([0-9]+)-[0-9]+", text),
    }


@question(29, "findall() with and without groups")
def q29():
    text = "10-20 and 30-40"
    show("Text:", text)
    for pattern, result in findall_variants(text).items():
        show(f"{pattern}:", result)
    print("No groups -> whole matches | one group -> that group | several groups -> tuples of groups.")


@question(30, "Why an email regex cannot prove an address exists")
def q30():
    print("A regex only checks the SHAPE of text. It cannot know whether a mailbox exists.")
    for address in ("nobody@no-such-domain-xyz.com", "asdf@gmail.com"):
        show(address, f"passes the regex: {EMAIL_RE.fullmatch(address) is not None} (existence unknown)")
    print("\nValid addresses a simple regex rejects:")
    for address in ("user@localhost", '"john doe"@example.com', "x@[192.168.0.1]"):
        show(address, f"passes the regex: {EMAIL_RE.fullmatch(address) is not None}")
    print("""
Why it matters
  - A well-formed address may have no mailbox, a typo in the domain, or belong to someone else.
  - The full email standard is far more complex than a short pattern.
  - Even a DNS lookup of the domain does not prove the mailbox exists.
  - The reliable check is to send a confirmation message and require the user to click a link.
  Use the regex only for quick feedback such as catching an obvious missing '@'.""")


# ======================================================================
#  B. sys AND COMMAND-LINE PROGRAMS
# ======================================================================
def version_report():
    return {
        "Python version": platform.python_version(),
        "sys.version": sys.version.replace("\n", " "),
        "sys.platform": sys.platform,
        "OS": platform.platform(),
        "Machine": platform.machine(),
    }


@question(31, "Python version and platform")
def q31():
    for label, value in version_report().items():
        show(label + ":", value)


def executable_report():
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    return {"sys.executable": sys.executable, "sys.prefix": sys.prefix, "Inside a virtual environment": in_venv}


@question(32, "Path of the running Python executable")
def q32():
    for label, value in executable_report().items():
        show(label + ":", value)


def list_arguments(argv):
    return [f"[{index}] {value}" for index, value in enumerate(argv)]


@question(33, "Command-line arguments with their index")
def q33():
    print("The real sys.argv of this run:")
    for line in list_arguments(sys.argv):
        print("  ", line)
    print("\nWhat it looks like for: python tool.py report.txt --verbose 3")
    for line in list_arguments(["tool.py", "report.txt", "--verbose", "3"]):
        print("  ", line)
    print("argv[0] is the script name; the real arguments start at argv[1].")


def greeting(words):
    return f"Hello, {' '.join(words)}!"


def greet_main(argv):
    if not argv:
        eprint("Usage: greet NAME [MORE NAME PARTS...]")
        return EXIT_USAGE
    print(greeting(argv))
    return EXIT_OK


@question(34, "Greeting program with a name argument")
def q34():
    run_cli_task(greet_main, ["Asha"], "greet NAME...   (try: Asha | \"Asha Rao\" | no arguments)")


def parse_number(text):
    try:
        return int(text)
    except ValueError:
        value = float(text)
        if value != value or abs(value) == float("inf"):
            raise ValueError("not finite")
        return value


def sum_main(argv):
    if len(argv) != 2:
        eprint(f"Usage: sum NUMBER1 NUMBER2   (got {len(argv)} argument(s))")
        return EXIT_USAGE
    try:
        first, second = parse_number(argv[0]), parse_number(argv[1])
    except ValueError:
        eprint(f"Error: both arguments must be numbers (got {argv[0]!r} and {argv[1]!r})")
        return EXIT_BAD_INPUT
    print(f"{format_number(first)} + {format_number(second)} = {format_number(first + second)}")
    return EXIT_OK


@question(35, "Sum of two numbers from the command line")
def q35():
    run_cli_task(sum_main, ["3", "4.5"], "sum A B   (try: 10 20 | 1 two | 5)")


class UsageError(Exception):
    pass


def require_args(argv, minimum, maximum=None):
    """Return argv unchanged if its length is acceptable; otherwise raise UsageError."""
    maximum = minimum if maximum is None else maximum
    if not minimum <= len(argv) <= maximum:
        expected = str(minimum) if minimum == maximum else f"{minimum} to {maximum}"
        raise UsageError(f"expected {expected} argument(s) but got {len(argv)}")
    return argv


@question(36, "Validate the argument count before using it")
def q36():
    argv = []
    try:
        print(argv[0])
    except IndexError as err:
        print("Unsafe argv[0] on empty arguments ->", type(err).__name__ + ":", err)
    for argv in ([], ["a"], ["a", "b", "c"]):
        try:
            print(f"{argv!r:<18} -> accepted:", require_args(argv, 1, 2))
        except UsageError as err:
            print(f"{argv!r:<18} -> rejected:", err)


def age_main(argv):
    if len(argv) != 1:
        eprint("Usage: age NUMBER")
        return EXIT_USAGE
    try:
        age = int(argv[0])
    except ValueError:
        eprint(f"Error: {argv[0]!r} is not a whole number")
        return EXIT_BAD_INPUT
    if not 0 <= age <= 120:
        eprint(f"Error: age {age} is outside 0-120")
        return EXIT_BAD_INPUT
    print(f"Age {age} accepted.")
    return EXIT_OK


@question(37, "Non-zero exit status for invalid input")
def q37():
    run_cli_task(age_main, ["25"], "age N   (try: 25 | abc | 200 | no arguments)")
    print("In a real script finish with sys.exit(code); shells see it as $? or $LASTEXITCODE.")


def stderr_demo(argv=None):
    print("normal result")                                  # standard output
    print("something went wrong", file=sys.stderr)          # standard error
    return EXIT_OK


@question(38, "Printing errors to sys.stderr")
def q38():
    code = "import sys\nprint('normal result')\nprint('something went wrong', file=sys.stderr)"
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    show("Captured stdout:", repr(result.stdout))
    show("Captured stderr:", repr(result.stderr))
    print("Redirect them separately, e.g.  python tool.py > out.txt 2> errors.txt")
    print("Errors on stderr stay visible (and out of the data) when stdout is piped or saved.")


def read_all_stdin(stream=None):
    stream = stream if stream is not None else sys.stdin
    return stream.read()


def stdin_main(argv):
    if sys.stdin.isatty():
        eprint("No piped input. Try:  echo hello world | python regex_sys_env_practice.py stdin")
        return EXIT_USAGE
    text = read_all_stdin()
    print(f"lines: {len(text.splitlines())} | words: {len(text.split())} | characters: {len(text)}")
    return EXIT_OK


@question(39, "Read all of standard input")
def q39():
    simulated_pipe = io.StringIO("first line\nsecond line has more words\n")
    text = read_all_stdin(simulated_pipe)
    show("Simulated piped text:", repr(text))
    show("Lines / words / chars:", f"{len(text.splitlines())} / {len(text.split())} / {len(text)}")
    print("\nFor the real thing run:  echo hello world | python regex_sys_env_practice.py stdin")
    print("(The menu does not read the real sys.stdin, because read() waits for end-of-input.)")


@question(40, "Entries in sys.path")
def q40():
    for index, entry in enumerate(sys.path):
        print(f"  [{index:>2}] {'(current directory)' if entry == '' else entry}  {'' if entry == '' or os.path.exists(entry) else '<- does not exist'}")
    print("\nPython searches these locations, in order, when you import a module.")


def is_at_least(major, minor, info=None):
    info = sys.version_info if info is None else info
    return tuple(info[:2]) >= (major, minor)


@question(41, "sys.version vs sys.version_info")
def q41():
    show("sys.version:", repr(sys.version))
    show("sys.version_info:", sys.version_info)
    show(".major / .minor:", f"{sys.version_info.major} / {sys.version_info.minor}")
    show("is_at_least(3, 8):", is_at_least(3, 8))
    print("\nWhy the tuple is for comparisons:")
    show("'3.10' > '3.9' (strings):", f"{'3.10' > '3.9'}  <- wrong: text is compared character by character")
    show("(3, 10) > (3, 9) (tuples):", f"{(3, 10) > (3, 9)}  <- correct")
    print("sys.version is a human-readable string with build details; sys.version_info is structured data.")


def deep_size(obj, seen=None):
    """Approximate total size of obj and everything it contains (each object counted once)."""
    seen = set() if seen is None else seen
    if id(obj) in seen:
        return 0
    seen.add(id(obj))
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        size += sum(deep_size(k, seen) + deep_size(v, seen) for k, v in obj.items())
    elif isinstance(obj, (list, tuple, set, frozenset)):
        size += sum(deep_size(item, seen) for item in obj)
    return size


@question(42, "Why sys.getsizeof() misses nested contents")
def q42():
    nested = [[1, 2, 3], [4, 5, 6], ["x" * 100, "y" * 100]]
    show("getsizeof(nested):", f"{sys.getsizeof(nested)} bytes (just the outer list's pointers)")
    show("getsizeof(inner list):", f"{sys.getsizeof(nested[2])} bytes")
    show("deep_size(nested):", f"{deep_size(nested)} bytes (everything reachable)")
    print("getsizeof() is shallow: it measures the container, not the objects it refers to.")


# ======================================================================
#  C. ENVIRONMENT VARIABLES
# ======================================================================
def get_setting(name, default=None, environ=None):
    environ = os.environ if environ is None else environ
    return environ.get(name, default)


@question(43, "Read a variable with a default")
def q43():
    show("APP_NAME (default MyApp):", get_setting("APP_NAME", "MyApp"))
    show("os.getenv('NO_SUCH_VAR'):", os.getenv("NO_SUCH_VAR"))
    show("os.getenv(..., 'fallback'):", os.getenv("NO_SUCH_VAR", "fallback"))


@question(44, "Set a variable for this process and read it back")
def q44():
    os.environ["PRACTICE_DEMO_VAR"] = "hello"
    try:
        show("os.environ read back:", os.environ["PRACTICE_DEMO_VAR"])
        child = subprocess.run([sys.executable, "-c", "import os; print(os.environ.get('PRACTICE_DEMO_VAR'))"],
                               capture_output=True, text=True)
        show("A child process sees:", child.stdout.strip())
    finally:
        os.environ.pop("PRACTICE_DEMO_VAR", None)
    show("After cleanup:", os.environ.get("PRACTICE_DEMO_VAR"))
    print("Values must be strings: os.environ['X'] = 5 would raise TypeError.")


def remove_env(name, environ=None):
    """Remove `name` if present. Returns True if it existed. Never raises KeyError."""
    environ = os.environ if environ is None else environ
    return environ.pop(name, None) is not None


@question(45, "Remove a variable safely")
def q45():
    os.environ["PRACTICE_TEMP"] = "x"
    show("remove_env (exists):", remove_env("PRACTICE_TEMP"))
    show("remove_env (again):", remove_env("PRACTICE_TEMP"))
    try:
        del os.environ["PRACTICE_TEMP"]
    except KeyError as err:
        show("del on a missing name:", f"KeyError {err}")
    print("pop(name, None) is the safe form: it never raises.")


def parse_port(text, default=None):
    if text is None or not str(text).strip():
        if default is None:
            raise ValueError("port is not set")
        return default
    try:
        port = int(str(text).strip())
    except ValueError:
        raise ValueError(f"port {text!r} is not a whole number") from None
    if not 1 <= port <= 65535:
        raise ValueError(f"port {port} is outside 1-65535")
    return port


@question(46, "Convert a port variable to an integer")
def q46():
    for value in ("8080", " 3000 ", "eighty", "70000", "", None):
        try:
            show(repr(value), parse_port(value, default=8000))
        except ValueError as err:
            show(repr(value), f"ERROR: {err}")


TRUE_WORDS = {"1", "true", "yes", "on", "y", "t"}
FALSE_WORDS = {"0", "false", "no", "off", "n", "f"}


def parse_bool(text, default=False):
    if text is None or not str(text).strip():
        return default
    word = str(text).strip().lower()
    if word in TRUE_WORDS:
        return True
    if word in FALSE_WORDS:
        return False
    raise ValueError(f"{text!r} is not a boolean (use true/false, yes/no, on/off or 1/0)")


@question(47, "Parse a debug setting explicitly")
def q47():
    for value in ("true", "FALSE", "1", "0", "Yes", " off ", "", None, "maybe"):
        try:
            show(repr(value), parse_bool(value))
        except ValueError as err:
            show(repr(value), f"ERROR: {err}")
    print("Never use bool(text): bool('false') is True because the string is not empty.")


def missing_variables(environ, names):
    """Names that are absent or blank (values are never returned)."""
    return [name for name in names if not environ.get(name, "").strip()]


@question(48, "Configuration checker for three variables")
def q48():
    required = ("DB_HOST", "DB_NAME", "DB_PASSWORD")
    cases = {
        "all set (placeholders)": {name: "placeholder" for name in required},
        "password missing": {"DB_HOST": "placeholder", "DB_NAME": "placeholder"},
        "blank values": {"DB_HOST": "  ", "DB_NAME": "", "DB_PASSWORD": "placeholder"},
    }
    for label, environ in cases.items():
        missing = missing_variables(environ, required)
        show(label + ":", "OK" if not missing else "missing " + ", ".join(missing))
    show("current environment:", missing_variables(os.environ, required) or "all present")


def compare_access(name, environ=None):
    environ = os.environ if environ is None else environ
    try:
        strict = environ[name]
    except KeyError:
        strict = "KeyError"
    return environ.get(name), strict


@question(49, "os.getenv('NAME') vs os.environ['NAME']")
def q49():
    got, strict = compare_access("NO_SUCH_VARIABLE_XYZ")
    show("os.getenv(missing):", got)
    show("os.environ[missing]:", strict)
    print("getenv()/environ.get() return None (or your default) when absent; environ[...] raises KeyError.")
    print("Use environ[...] for settings that MUST exist, so a missing one fails immediately and loudly.")


@question(50, "Why os.environ changes are not permanent")
def q50():
    set_it = "import os; os.environ['PRACTICE_TEMP_VAR'] = 'set-in-process-1'; print('process 1 sees:', os.environ['PRACTICE_TEMP_VAR'])"
    look = "import os; print('process 2 sees:', os.environ.get('PRACTICE_TEMP_VAR'))"
    for code in (set_it, look):
        print(subprocess.run([sys.executable, "-c", code], capture_output=True, text=True).stdout.strip())
    print("""
Each process gets its OWN copy of the environment when it starts. Changing os.environ changes
that copy (and what child processes inherit), not the operating system's stored settings, your
shell, or other programs. The change disappears when the process ends.

To make a variable persist:
  Windows  setx NAME value   (affects NEW terminals) or System Properties > Environment Variables
  Linux/macOS  add  export NAME=value  to ~/.bashrc, ~/.zshrc or ~/.profile
  Applications  use a .env file or the hosting platform's settings""")


ENV_EXAMPLE_TEXT = """# Copy this file to .env and replace the placeholder values.
# .env holds real settings and must NEVER be committed to Git.
APP_NAME=MyApp
APP_MODE=development
APP_PORT=8000
DEBUG=false
DB_HOST=localhost
DB_NAME=your_database_name
DB_PASSWORD=change-me
SECRET_KEY=replace-with-a-long-random-string
"""


@question(51, "Create a .env.example file")
def q51():
    OUT.mkdir(exist_ok=True)
    path = OUT / ".env.example"
    if path.exists():
        print(f"{path} already exists (left unchanged).")
    else:
        path.write_text(ENV_EXAMPLE_TEXT, encoding="utf-8")
        print(f"Created {path}")
    print("\n" + path.read_text(encoding="utf-8"))
    print("Every value here is a harmless placeholder, so this file is safe to commit.")


@question(52, "Why .env belongs in .gitignore")
def q52():
    print("""A real .env contains passwords, tokens and keys. Reasons to keep it out of Git:
  - Git history is permanent: a secret committed once stays in old commits even after deletion.
  - Repositories are copied, forked, cloned and pushed to remote services, and many people can read them.
  - Bots scan public repositories for leaked keys within minutes.
  - Each developer and each environment (test, production) needs DIFFERENT values anyway.

Typical .gitignore lines:
      .env
      .env.*
      !.env.example      <- the placeholder template IS committed

If a secret was committed by mistake: revoke or rotate it first (removing the file is not enough),
then remove it from the repository history.""")


def parse_env_text(text):
    """Small .env parser: KEY=VALUE lines, # comments, optional 'export ' prefix and quotes."""
    values = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].lstrip()
        key, separator, value = line.partition("=")
        key, value = key.strip(), value.strip()
        if not separator or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        elif " #" in value:
            value = value.split(" #", 1)[0].rstrip()
        values[key] = value
    return values


def load_env_file(path, override=False):
    """Load `path` into os.environ. Returns (method used, names loaded)."""
    path = Path(path)
    try:
        from dotenv import dotenv_values, load_dotenv
    except ImportError:
        values = parse_env_text(path.read_text(encoding="utf-8"))
        for key, value in values.items():
            if override or key not in os.environ:
                os.environ[key] = value
        return "built-in fallback parser (python-dotenv is not installed)", sorted(values)
    load_dotenv(dotenv_path=path, override=override)
    return "python-dotenv", sorted(dotenv_values(path))


@question(53, "Load a .env file with python-dotenv")
def q53():
    OUT.mkdir(exist_ok=True)
    path = OUT / "demo.env"
    path.write_text("PRACTICE_APP_NAME=Demo App\nPRACTICE_PORT=9090\nPRACTICE_SECRET=not-a-real-secret\n", encoding="utf-8")
    try:
        method, names = load_env_file(path)
        show("Loaded using:", method)
        for name in names:
            value = os.environ.get(name, "")
            print(f"  {name:<20}{'set (value hidden)' if 'SECRET' in name else value}")
    finally:
        for name in ("PRACTICE_APP_NAME", "PRACTICE_PORT", "PRACTICE_SECRET"):
            os.environ.pop(name, None)
        path.unlink(missing_ok=True)
    print("""
With python-dotenv installed (pip install python-dotenv):
    from dotenv import load_dotenv
    load_dotenv()                      # reads .env in the current folder
    import os; port = int(os.getenv("APP_PORT", "8000"))
By default load_dotenv() does NOT overwrite variables that are already set in the real environment
(pass override=True to change that).""")


SECRET_PATTERN = re.compile(r"(?i)\b(password|passwd|token|secret|api[_-]?key)\b(\s*[=:]\s*)\S+")


def redact(message, secrets=()):
    """Hide key=value secrets and any exact secret strings in a log message."""
    message = SECRET_PATTERN.sub(lambda m: f"{m.group(1)}{m.group(2)}***", message)
    for secret in secrets:
        if secret:
            message = message.replace(secret, "***")
    return message


@question(54, "Why secrets must not be printed in logs")
def q54():
    print("""Logs are written to disk, copied to backups and search tools, shown on dashboards, pasted into
bug reports, and read by many people and systems that should never see credentials. A secret in a
log is effectively published, and it cannot be taken back. Log THAT a setting is set, not its value.
""")
    risky = "Connecting with password=hunter2 and token: abc123 to db"
    show("Unsafe log line:", risky)
    show("After redact():", redact(risky))
    show("Exact-value redaction:", redact("Key is hunter2 here", secrets=["hunter2"]))


# ======================================================================
#  D. INTEGRATED PRACTICE
# ======================================================================
def is_email_like(text):
    return EMAIL_RE.fullmatch(text.strip()) is not None


def email_main(argv):
    if not argv:
        eprint("Usage: email ADDRESS [ADDRESS...]")
        return EXIT_USAGE
    invalid = 0
    for address in argv:
        ok = is_email_like(address)
        invalid += not ok
        print(f"{'VALID  ' if ok else 'INVALID'} {address}")
    print(f"{len(argv) - invalid} valid, {invalid} invalid (format check only; existence is not verified)")
    return EXIT_OK if not invalid else EXIT_FAILED


@question(55, "Command-line email-like validator")
def q55():
    run_cli_task(email_main, ["asha@example.com", "bad@@mail", "team@shop.co.in"],
                 "email ADDRESS...   (try your own addresses; exit code 1 if any is invalid)")


LEVEL_RE = re.compile(r"\b(DEBUG|INFO|WARNING|ERROR|CRITICAL)\b")


def count_log_levels(lines):
    """Count the first level keyword on each line; returns (Counter, lines without a level)."""
    counts, unmatched = Counter(), 0
    for line in lines:
        match = LEVEL_RE.search(line)
        if match:
            counts[match.group(1)] += 1
        elif line.strip():
            unmatched += 1
    return counts, unmatched


def read_lines(path):
    """Return (lines, error message)."""
    try:
        with Path(path).open("r", encoding="utf-8", errors="replace") as handle:
            return handle.read().splitlines(), None
    except FileNotFoundError:
        return None, f"file not found: {path}"
    except IsADirectoryError:
        return None, f"{path} is a folder, not a file"
    except OSError as err:
        return None, f"cannot read {path}: {err.strerror or err}"


def logs_main(argv):
    if len(argv) > 1:
        eprint("Usage: logs [FILE]")
        return EXIT_USAGE
    _, sample_log = ensure_samples()
    path = argv[0] if argv else sample_log
    lines, error = read_lines(path)
    if error:
        eprint("Error:", error)
        return EXIT_BAD_INPUT
    counts, unmatched = count_log_levels(lines)
    total = sum(counts.values())
    for level in ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"):
        print(f"  {level:<9}{counts[level]:>4}  {'#' * counts[level]}")
    print(f"  {'Total':<9}{total:>4}   (lines without a level: {unmatched})")
    return EXIT_OK


@question(56, "Log analyzer: count log levels")
def q56():
    _, sample_log = ensure_samples()
    run_cli_task(logs_main, [str(sample_log)], "logs [FILE]   (try: missing.log)")


def inspect_text(text):
    without_emails = EMAIL_RE.sub(" ", text)
    return {
        "lines": len(text.splitlines()),
        "words": len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", without_emails)),
        "numbers": len(re.findall(r"[0-9]+", without_emails)),
        "emails": len(EMAIL_RE.findall(text)),
    }


def inspect_main(argv):
    if len(argv) > 1:
        eprint("Usage: inspect [FILE]")
        return EXIT_USAGE
    sample_text, _ = ensure_samples()
    path = Path(argv[0]) if argv else sample_text
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        eprint(f"Error: file not found: {path}")
        return EXIT_BAD_INPUT
    except OSError as err:
        eprint(f"Error: cannot read {path}: {err.strerror or err}")
        return EXIT_BAD_INPUT
    for label, value in inspect_text(text).items():
        print(f"  {label.capitalize():<18}{value}")
    return EXIT_OK


@question(57, "Text-file inspector")
def q57():
    sample_text, _ = ensure_samples()
    run_cli_task(inspect_main, [str(sample_text)], "inspect [FILE]   (try: missing.txt)")


def search_lines(lines, term, regex=False, ignore_case=False):
    """Return [(line number, line)] containing `term`. Raises re.error for a bad regex."""
    pattern = re.compile(term if regex else re.escape(term), re.IGNORECASE if ignore_case else 0)
    return [(number, line) for number, line in enumerate(lines, start=1) if pattern.search(line)]


def search_main(argv):
    positional, regex, ignore_case = [], False, False
    for arg in argv:
        if arg in ("-r", "--regex"):
            regex = True
        elif arg in ("-i", "--ignore-case"):
            ignore_case = True
        elif arg.startswith("-") and len(arg) > 1:
            eprint(f"Error: unknown option {arg}")
            return EXIT_USAGE
        else:
            positional.append(arg)
    if len(positional) != 2 or not positional[1]:
        eprint("Usage: search FILE TERM [-r|--regex] [-i|--ignore-case]")
        return EXIT_USAGE
    lines, error = read_lines(positional[0])
    if error:
        eprint("Error:", error)
        return EXIT_BAD_INPUT
    try:
        hits = search_lines(lines, positional[1], regex, ignore_case)
    except re.error as err:
        eprint(f"Error: invalid regular expression: {err}")
        return EXIT_BAD_INPUT
    for number, line in hits:
        print(f"{number:>5}: {line}")
    print(f"{len(hits)} matching line(s) of {len(lines)}.")
    return EXIT_OK if hits else EXIT_FAILED


@question(58, "File search: literal and regex")
def q58():
    sample_text, _ = ensure_samples()
    run_cli_task(search_main, [str(sample_text), "python", "-i"],
                 "search FILE TERM [-r] [-i]   (try: <file> \"[0-9]{4}\" -r | <file> \"(bad\" -r)")


class ConfigError(Exception):
    pass


APP_MODES = ("development", "testing", "production")


def load_app_config(environ):
    """Build the application configuration, or raise ConfigError listing every problem."""
    problems = []
    name = environ.get("APP_NAME", "").strip() or "MyApp"
    mode = (environ.get("APP_MODE", "").strip() or "development").lower()
    if mode not in APP_MODES:
        problems.append(f"APP_MODE must be one of {', '.join(APP_MODES)} (got {mode!r})")
    try:
        port = parse_port(environ.get("APP_PORT"), default=8000)
    except ValueError as err:
        port = None
        problems.append(f"APP_PORT: {err}")
    if problems:
        raise ConfigError("; ".join(problems))
    return {"name": name, "mode": mode, "port": port}


def app_main(argv=None, environ=None):
    environ = os.environ if environ is None else environ
    try:
        config = load_app_config(environ)
    except ConfigError as err:
        eprint("Configuration error:", err)
        return EXIT_BAD_INPUT
    print(f"{config['name']} starting in {config['mode']} mode on port {config['port']}")
    return EXIT_OK


@question(59, "App configured by environment variables")
def q59():
    print("Reads APP_NAME, APP_MODE and APP_PORT (all optional).")
    print(f"[exit code {app_main()}]")
    for label, environ in (("valid", {"APP_NAME": "Shop", "APP_MODE": "Production", "APP_PORT": "8080"}),
                           ("invalid", {"APP_MODE": "prod", "APP_PORT": "x"})):
        print(f"\nDemo ({label}): {environ}")
        print(f"[exit code {app_main(environ=environ)}]")


REQUIRED_VARIABLES = ("DB_HOST", "DB_NAME", "DB_PASSWORD", "APP_PORT")


def check_required(environ):
    """Return (missing names, invalid descriptions, status code). Never includes values."""
    missing = missing_variables(environ, REQUIRED_VARIABLES)
    invalid = []
    if "APP_PORT" not in missing:
        try:
            parse_port(environ.get("APP_PORT"))
        except ValueError:
            invalid.append("APP_PORT is not a valid port (1-65535)")
    code = (1 if missing else 0) | (2 if invalid else 0)
    return missing, invalid, code


def check_main(argv=None, environ=None):
    environ = os.environ if environ is None else environ
    missing, invalid, code = check_required(environ)
    for name in REQUIRED_VARIABLES:
        status = "MISSING" if name in missing else ("INVALID" if invalid and name == "APP_PORT" else "present")
        print(f"  {name:<12}{status}")
    for problem in invalid:
        eprint("  INVALID:", problem)
    if missing:
        eprint("  Missing:", ", ".join(missing))
    return code


@question(60, "Config checker with useful exit codes")
def q60():
    print("Required:", ", ".join(REQUIRED_VARIABLES), "| exit code 0 ok, 1 missing, 2 invalid, 3 both")
    placeholder = "placeholder"
    demos = {
        "everything fine": {"DB_HOST": placeholder, "DB_NAME": placeholder, "DB_PASSWORD": placeholder, "APP_PORT": "8000"},
        "password missing": {"DB_HOST": placeholder, "DB_NAME": placeholder, "APP_PORT": "8000"},
        "bad port": {"DB_HOST": placeholder, "DB_NAME": placeholder, "DB_PASSWORD": placeholder, "APP_PORT": "http"},
        "missing and bad": {"DB_HOST": placeholder, "APP_PORT": "99999"},
    }
    for label, environ in demos.items():
        print(f"\n--- {label} ---")
        print(f"[exit code {check_main(environ=environ)}]")
    print("\nCurrent environment:")
    print(f"[exit code {check_main()}]")


# ======================================================================
#  TEST CASES (plain asserts: work with this file's runner AND with pytest)
# ======================================================================
def test_q01_digit_sequences():
    assert digit_sequences("Call 555 or 1234 now") == ["555", "1234"]
    assert digit_sequences("no digits") == []


def test_q02_lowercase_words():
    assert lowercase_words("Hello world 123abc foo_bar x") == ["world", "x"]


def test_q03_vowel_words():
    assert vowel_words("An apple a day, orange umbrella") == ["An", "apple", "a", "orange", "umbrella"]
    assert vowel_words("The sky") == []


def test_q04_ing_words():
    assert ing_words("Running and jumping, ing king") == ["Running", "jumping", "king"]


def test_q05_years():
    assert four_digit_years("In 1999 and 2024, not 12345 or 3025 or 1850") == ["1999", "2024"]


def test_q06_whole_word():
    assert len(find_whole_word("cat concatenate cat. category", "cat")) == 2
    assert find_whole_word("bobcat", "cat") == []
    assert len(find_whole_word("a+b and a+b", "a+b")) == 2              # re.escape keeps '+' literal
    assert find_whole_word("x a.b y", "a.b") == [(2, 5)]


def test_q07_whitespace():
    assert collapse_whitespace("a  b\t\nc") == "a b c"


def test_q08_remove_digits():
    assert remove_digits("a1b22c333") == "abc"


def test_q09_python_replace():
    assert shout_python("Python python PYTHON") == "PYTHON PYTHON PYTHON"


def test_q10_split():
    assert split_fields("a, b;c  d,,e") == ["a", "b", "c", "d", "e"]
    assert split_fields("  ,; ") == []


def test_q11_username():
    assert is_valid_username("asha_01")
    assert not is_valid_username("abcd")
    assert not is_valid_username("a" * 16)
    assert is_valid_username("a" * 15) and is_valid_username("a" * 5)
    assert not is_valid_username("bad name")


def test_q12_six_digits():
    assert is_six_digits("123456")
    assert not is_six_digits("12345") and not is_six_digits("1234567") and not is_six_digits("12345a")


def test_q13_emails():
    assert find_emails("Mail a.b@x.com, c_d@shop.co.in. Not bad@@x or name@host") == ["a.b@x.com", "c_d@shop.co.in"]


def test_q14_dates_dmy():
    assert find_dates_dmy("25-12-2026 and 01-01-2027, not 5-1-2026 or 32-01-2026") == ["25-12-2026", "01-01-2027"]


def test_q15_dates_ymd():
    assert find_dates_ymd("2026/12/20, 2027/01/05, 2026/13/01") == ["2026/12/20", "2027/01/05"]


def test_q16_repeated_words():
    assert repeated_words("This is the the best best of all") == ["the", "best"]
    assert repeated_words("the theme") == []
    assert repeated_words("Is is fine") == ["Is"]


def test_q17_after_colon():
    assert words_after_colon("Note: remember. Items: apples. 10:30") == ["remember", "apples"]


def test_q18_brackets():
    assert bracket_contents("[a] x [b c] []") == ["a", "b c", ""]


def test_q19_mask():
    assert mask_all_but_last_four("1234567890") == "******7890"
    assert mask_all_but_last_four("1234-5678-9012-3456") == "****-****-****-3456"
    assert mask_all_but_last_four("1234") == "1234"
    assert mask_all_but_last_four("12") == "12"


def test_q20_named_groups():
    assert parse_date_parts("2026-12-20") == {"year": 2026, "month": 12, "day": 20}
    assert parse_date_parts("20-12-2026") is None


def test_q21_match_methods():
    result = compare_match_methods(r"world", "hello world")
    assert result == {"search": "world", "match": None, "fullmatch": None}
    result = compare_match_methods(r"hello", "hello world")
    assert result == {"search": "hello", "match": "hello", "fullmatch": None}
    assert compare_match_methods(r"hello world", "hello world")["fullmatch"] == "hello world"


def test_q22_greedy():
    result = greedy_vs_lazy("<b>x</b> <i>y</i>")
    assert result["greedy <.+>"] == ["<b>x</b> <i>y</i>"]
    assert result["lazy <.+?>"] == ["<b>", "</b>", "<i>", "</i>"]


def test_q23_finditer():
    assert numbers_with_positions("ab 12 c 345") == [("12", 3, 5), ("345", 8, 11)]


def test_q24_verbose():
    assert DATE_VERBOSE_RE.match("2026-12-20").groupdict() == {"year": "2026", "month": "12", "day": "20"}
    assert DATE_VERBOSE_RE.match("2026-13-01") is None


def test_q25_lookahead():
    assert numbers_before_unit("5 kg, 12kg, 3 lb, 2.5 kg, 40 kgs", "kg") == ["5", "12", "2.5"]


def test_q26_lookbehind():
    assert amounts_after_currency("$4.50 €3 900 £7.25") == ["4.50", "3", "7.25"]
    assert amounts_after_currency("$4.50 €3", "$") == ["4.50"]


def test_q27_escape():
    assert find_literal("x a+b*(c) y", "a+b*(c)") == ["a+b*(c)"]
    assert re.findall("a+b*(c)", "x a+b*(c) y") == []


def test_q28_not_followed_by_digit():
    spans = word_not_followed_by_number("version 2, version, versions 4, version  3", "version")
    assert len(spans) == 1


def test_q29_findall_variants():
    result = findall_variants("10-20 and 30-40")
    assert result["(\\d+)-(\\d+)"] == [("10", "20"), ("30", "40")]
    assert result["(?:\\d+)-(?:\\d+)"] == ["10-20", "30-40"]
    assert result["(\\d+)-\\d+"] == ["10", "30"]


def test_q30_email_regex_limits():
    assert is_email_like("nobody@no-such-domain-xyz.com")        # well-formed, existence unknown
    assert not is_email_like("user@localhost")                   # valid in some systems, rejected by this pattern


def test_q31_version_report():
    report = version_report()
    assert report["Python version"].count(".") >= 1 and "sys.platform" in report


def test_q33_list_arguments():
    assert list_arguments(["tool.py", "a b"]) == ["[0] tool.py", "[1] a b"]


def test_q34_greet():
    assert greeting(["Asha", "Rao"]) == "Hello, Asha Rao!"
    assert greet_main([]) == EXIT_USAGE


def test_q35_sum():
    assert sum_main(["3", "4"]) == EXIT_OK
    assert sum_main(["3"]) == EXIT_USAGE
    assert sum_main(["3", "x"]) == EXIT_BAD_INPUT


def test_q36_require_args():
    assert require_args(["a"], 1) == ["a"]
    for bad in ([], ["a", "b", "c"]):
        try:
            require_args(bad, 1, 2)
        except UsageError:
            continue
        raise AssertionError("expected UsageError")


def test_q37_age():
    assert age_main(["25"]) == EXIT_OK
    assert age_main(["abc"]) == EXIT_BAD_INPUT
    assert age_main(["200"]) == EXIT_BAD_INPUT
    assert age_main([]) == EXIT_USAGE


def test_q39_stdin():
    assert read_all_stdin(io.StringIO("a b\nc")) == "a b\nc"


def test_q41_version_compare():
    assert is_at_least(3, 8, (3, 12, 1))
    assert not is_at_least(3, 13, (3, 12, 1))
    assert is_at_least(3, 9, (3, 10, 0)) and "3.10" < "3.9"


def test_q42_deep_size():
    nested = [[1, 2, 3], ["x" * 100]]
    assert deep_size(nested) > sys.getsizeof(nested) + sys.getsizeof(nested[0])


def test_q43_get_setting():
    assert get_setting("APP_NAME", "MyApp", {}) == "MyApp"
    assert get_setting("APP_NAME", "MyApp", {"APP_NAME": "Shop"}) == "Shop"


def test_q44_set_and_read_back():
    os.environ["PRACTICE_TEST_VAR"] = "value"
    try:
        assert os.environ["PRACTICE_TEST_VAR"] == "value"
    finally:
        os.environ.pop("PRACTICE_TEST_VAR", None)
    assert "PRACTICE_TEST_VAR" not in os.environ


def test_q45_remove_env():
    environ = {"A": "1"}
    assert remove_env("A", environ) is True
    assert remove_env("A", environ) is False
    assert environ == {}


def test_q46_port():
    assert parse_port("8080") == 8080 and parse_port(" 3000 ") == 3000
    assert parse_port("", default=8000) == 8000 and parse_port(None, default=1) == 1
    for bad in ("eighty", "0", "70000", "-5"):
        try:
            parse_port(bad)
        except ValueError:
            continue
        raise AssertionError(f"{bad!r} should be rejected")


def test_q47_bool():
    assert [parse_bool(v) for v in ("true", "FALSE", "1", "0", " Yes ", "off")] == [True, False, True, False, True, False]
    assert parse_bool(None, default=True) is True and parse_bool("", default=False) is False
    try:
        parse_bool("maybe")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_q48_missing_variables():
    assert missing_variables({"A": "x", "B": " "}, ("A", "B", "C")) == ["B", "C"]
    assert missing_variables({"A": "x"}, ("A",)) == []


def test_q49_getenv_vs_environ():
    assert compare_access("X", {}) == (None, "KeyError")
    assert compare_access("X", {"X": "1"}) == ("1", "1")


def test_q51_env_example_has_only_placeholders():
    assert "change-me" in ENV_EXAMPLE_TEXT and "NEVER be committed" in ENV_EXAMPLE_TEXT


def test_q53_env_parser():
    text = "# comment\nA=1\nexport B='two words'\nC = x # note\n\nbad line\n1X=no\n"
    assert parse_env_text(text) == {"A": "1", "B": "two words", "C": "x"}


def test_q53_load_env_file_does_not_override():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "t.env"
        path.write_text("PRACTICE_T1=from_file\nPRACTICE_T2=from_file\n", encoding="utf-8")
        os.environ["PRACTICE_T1"] = "already_set"
        try:
            load_env_file(path)
            assert os.environ["PRACTICE_T1"] == "already_set"
            assert os.environ["PRACTICE_T2"] == "from_file"
        finally:
            os.environ.pop("PRACTICE_T1", None)
            os.environ.pop("PRACTICE_T2", None)


def test_q54_redact():
    assert redact("password=hunter2 ok") == "password=*** ok"
    assert redact("token: abc123") == "token: ***"
    assert redact("secret hunter2 x", secrets=["hunter2"]) == "secret *** x"
    assert "hunter2" not in redact("API_KEY = hunter2")


def test_q55_email_validator():
    assert is_email_like("a@b.com") and not is_email_like("a@@b.com") and not is_email_like("a b@c.com")
    assert email_main([]) == EXIT_USAGE


def test_q56_log_levels():
    counts, unmatched = count_log_levels(["x ERROR a", "INFO b", "plain", "", "ERROR c"])
    assert counts["ERROR"] == 2 and counts["INFO"] == 1 and unmatched == 1


def test_q57_inspect_text():
    report = inspect_text("Hello world 42\nMail a@b.com now 7\n")
    assert report == {"lines": 2, "words": 4, "numbers": 2, "emails": 1}


def test_q58_search():
    lines = ["Python rocks", "no match", "python again", "year 2026"]
    assert search_lines(lines, "python") == [(3, "python again")]
    assert [n for n, _ in search_lines(lines, "python", ignore_case=True)] == [1, 3]
    assert search_lines(lines, "[0-9]{4}", regex=True) == [(4, "year 2026")]
    assert search_lines(lines, "a.b") == []
    try:
        search_lines(lines, "(bad", regex=True)
    except re.error:
        pass
    else:
        raise AssertionError("expected re.error")


def test_q59_app_config():
    assert load_app_config({}) == {"name": "MyApp", "mode": "development", "port": 8000}
    assert load_app_config({"APP_NAME": "Shop", "APP_MODE": "Production", "APP_PORT": "8080"}) == \
        {"name": "Shop", "mode": "production", "port": 8080}
    for bad in ({"APP_MODE": "prod"}, {"APP_PORT": "x"}):
        try:
            load_app_config(bad)
        except ConfigError:
            continue
        raise AssertionError("expected ConfigError")
    assert app_main(environ={"APP_PORT": "x"}) == EXIT_BAD_INPUT


def test_q60_check_required():
    good = {"DB_HOST": "h", "DB_NAME": "n", "DB_PASSWORD": "p", "APP_PORT": "80"}
    assert check_required(good)[2] == 0
    assert check_required({**good, "DB_PASSWORD": ""})[2] == 1
    assert check_required({**good, "APP_PORT": "web"})[2] == 2
    assert check_required({"APP_PORT": "99999"})[2] == 3


def run_tests():
    """Run every test_ function in this file; returns the number of failures."""
    tests = sorted((name, func) for name, func in globals().items() if name.startswith("test_") and callable(func))
    failures = 0
    for name, func in tests:
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                func()                                    # hide the demo output of the functions under test
            print(f"  PASS  {name}")
        except Exception as err:                       # AssertionError or an unexpected error
            failures += 1
            print(f"  FAIL  {name}: {type(err).__name__}: {err}")
    print(f"\n{len(tests) - failures} of {len(tests)} tests passed.")
    return failures


# ======================================================================
#  MENU AND COMMAND-LINE DISPATCH
# ======================================================================
def show_menu():
    print("\n" + "=" * 66)
    print("   Regex, sys, environment variables and command-line practice")
    print("=" * 66)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")
    print("\n  t = run all test cases")


def menu():
    show_menu()
    while True:
        choice = input("\nNumber (m = menu, t = tests, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            return EXIT_OK
        if choice == "m":
            show_menu()
            continue
        if choice == "t":
            run_tests()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 60.")
            continue
        number = int(choice)
        print(f"\n--- Q{number}: {QUESTIONS[number][0]} ---")
        try:
            QUESTIONS[number][1]()
        except (KeyboardInterrupt, EOFError):
            print("\n(Cancelled.)")


def version_main(argv):
    for label, value in version_report().items():
        show(label + ":", value)
    return EXIT_OK


def executable_main(argv):
    for label, value in executable_report().items():
        show(label + ":", value)
    return EXIT_OK


def args_main(argv):
    for line in list_arguments([sys.argv[0]] + list(argv)):
        print(line)
    return EXIT_OK


def syspath_main(argv):
    for index, entry in enumerate(sys.path):
        print(f"[{index}] {entry}")
    return EXIT_OK


def run_tests_main(argv):
    return EXIT_OK if run_tests() == 0 else EXIT_FAILED


COMMANDS = {
    "greet": greet_main, "sum": sum_main, "age": age_main, "args": args_main, "version": version_main,
    "executable": executable_main, "stderr": stderr_demo, "stdin": stdin_main, "syspath": syspath_main,
    "email": email_main, "logs": logs_main, "inspect": inspect_main, "search": search_main,
    "app": app_main, "check": check_main, "test": run_tests_main,
}


def entry_point(argv):
    arguments = argv[1:]
    if not arguments:
        return menu()
    command = arguments[0].lower()
    if command in COMMANDS:
        return COMMANDS[command](arguments[1:])
    eprint(f"Unknown command '{arguments[0]}'. Available: {', '.join(COMMANDS)}")
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(entry_point(sys.argv))