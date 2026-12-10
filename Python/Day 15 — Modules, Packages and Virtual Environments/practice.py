"""
modules_packages_practice.py
----------------------------
48 practice demos on modules, packages, the main guard, the standard library,
pip and virtual environments, plus a practical calculator project.

  A - Modules and imports          (Q1-10)
  B - Packages                     (Q11-18)
  C - if __name__ == "__main__"    (Q19-23)
  D - Standard library & 3rd party (Q24-30)
  E - pip and virtual environments (Q31-40)
  F - Practical application        (Q41-48)

How it works: modules and packages need several files, so each demo builds
its files in a temporary folder, prints them, runs them with your Python and
shows the output. Folders are deleted when the program exits.
Steps that need the internet (pip install) ask first. Shell-only steps such as
activate/deactivate are shown as PowerShell commands, because a script cannot
activate an environment in your terminal.

Run the file, type a question number (1-48), 'm' for the menu, 0 to quit.
Needs Python 3.8 or newer.
"""

import atexit
import contextlib
import json
import os
import random
import shutil
import statistics
import subprocess
import sys
import tempfile
import textwrap
from datetime import date, datetime
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - Modules and Imports", 1, 10),
    ("B - Packages", 11, 18),
    ("C - The Main Guard", 19, 23),
    ("D - Standard Library & Third-Party Packages", 24, 30),
    ("E - pip and Virtual Environments", 31, 40),
    ("F - Practical Application: Calculator", 41, 48),
]


def question(number, title):
    """Register a function as demo `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  HELPERS: build files, run them, print results
# ======================================================================
@contextlib.contextmanager
def workspace():
    """A temporary project folder that is deleted afterwards."""
    base = Path(tempfile.mkdtemp(prefix="pyproject_demo_"))
    try:
        yield base
    finally:
        shutil.rmtree(base, ignore_errors=True)


def write_files(base, files):
    """Write {relative_path: text} into `base`, creating folders as needed."""
    for rel, content in files.items():
        path = base / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")


def show_file(base, rel):
    print(f"\n--- {rel} ---")
    print((base / rel).read_text(encoding="utf-8").rstrip() or "(empty file)")


def run_cmd(cmd, cwd=None, stdin=None, shown=None, timeout=120):
    """Run a command, print it and its output, and return the result."""
    print(f"\n$ {shown or ' '.join(str(c) for c in cmd)}")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    try:
        result = subprocess.run(cmd, cwd=cwd, input=stdin, capture_output=True,
                                text=True, encoding="utf-8", errors="replace",
                                env=env, timeout=timeout)
    except subprocess.TimeoutExpired:
        print("(timed out)")
        return None
    print((result.stdout + result.stderr).rstrip() or "(no output)")
    return result


def run_py(base, *args, stdin=None):
    """Run `python <args>` inside the project folder."""
    shown = "python " + " ".join(f'"{a}"' if " " in a else a for a in args)
    return run_cmd([sys.executable, *args], cwd=base, stdin=stdin, shown=shown)


def demo(files, runs, hide=()):
    """Create `files`, show them, then run each argument tuple in `runs`."""
    with workspace() as base:
        write_files(base, files)
        print("Files created:", ", ".join(files))
        for rel in files:
            if rel not in hide:
                show_file(base, rel)
        for args in runs:
            run_py(base, *args)


def commands(title, lines):
    """Print shell commands the user should type themselves."""
    print(title)
    for line in lines:
        print("   ", line)


def confirm(prompt):
    return input(f"{prompt} (y/n): ").strip().lower().startswith("y")


# ---- virtual-environment helpers (one shared temp folder per session) ----
_ENV = {"base": None}


def env_base():
    if _ENV["base"] is None:
        _ENV["base"] = Path(tempfile.mkdtemp(prefix="venv_demo_"))
        atexit.register(shutil.rmtree, _ENV["base"], ignore_errors=True)
    return _ENV["base"]


def venv_python(venv_dir):
    sub = "Scripts/python.exe" if os.name == "nt" else "bin/python"
    return Path(venv_dir) / sub


def ensure_venv(name=".venv"):
    """Create the virtual environment if it does not exist yet; return its path."""
    path = env_base() / name
    if not venv_python(path).exists():
        print(f"(creating {name} - this takes a few seconds...)")
        subprocess.run([sys.executable, "-m", "venv", str(path)], check=True,
                       capture_output=True, text=True, timeout=180)
    return path


def in_venv(venv, *args):
    """Run `<venv python> <args>` and print the output."""
    name = Path(venv).name
    shown = f"{name}\\python " + " ".join(args)
    return run_cmd([str(venv_python(venv)), *args], cwd=env_base(), shown=shown, timeout=300)


def venv_packages(venv):
    result = subprocess.run([str(venv_python(venv)), "-m", "pip", "freeze", "--all"],
                            capture_output=True, text=True, timeout=120)
    return set(result.stdout.split())


# ======================================================================
#  SOURCE FILES SHARED BY SEVERAL DEMOS
# ======================================================================
ARITHMETIC = '''
# arithmetic.py - basic arithmetic functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
'''

PRIMES = '''
# primes.py
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
'''

TEXT_TOOLS = '''
# text_tools.py
def shout(text):
    return text.upper() + "!"

def count_vowels(text):
    return sum(1 for ch in text.lower() if ch in "aeiou")
'''

MATHTOOLS = '''
# mathtools.py - reusable functions plus a demo that runs only when executed directly
print(f"[mathtools] module code running, __name__ = {__name__!r}")

def square(n):
    return n * n

def cube(n):
    return n ** 3

if __name__ == "__main__":
    print("Running mathtools directly - demo section:")
    print("square(4) =", square(4))
    print("cube(3)   =", cube(3))
'''


# ======================================================================
#  A - MODULES AND IMPORTS
# ======================================================================
@question(1, "Create arithmetic.py module")
def q1():
    demo({"arithmetic.py": ARITHMETIC},
         [("-c", "import arithmetic as a; print(a.add(8, 2), a.subtract(8, 2), "
                 "a.multiply(8, 2), a.divide(8, 2))")])


@question(2, "Import the whole module and call each function")
def q2():
    main = '''
    import arithmetic

    print("add      :", arithmetic.add(10, 5))
    print("subtract :", arithmetic.subtract(10, 5))
    print("multiply :", arithmetic.multiply(10, 5))
    print("divide   :", arithmetic.divide(10, 5))
    '''
    demo({"arithmetic.py": ARITHMETIC, "main.py": main}, [("main.py",)], hide=("arithmetic.py",))


@question(3, "Import only two selected functions")
def q3():
    main = '''
    from arithmetic import add, multiply   # only these two names are imported

    print(add(4, 6), multiply(4, 6))
    '''
    demo({"arithmetic.py": ARITHMETIC, "main.py": main}, [("main.py",)], hide=("arithmetic.py",))


@question(4, "Import math with an alias: square root")
def q4():
    main = '''
    import math as m          # "m" is a short alias for the math module

    number = 144
    print(f"Square root of {number} =", m.sqrt(number))
    '''
    demo({"main.py": main}, [("main.py",)])


@question(5, "Module with a constant and three functions")
def q5():
    circle = '''
    # circle.py
    PI = 3.14159

    def area(r):
        return PI * r ** 2

    def circumference(r):
        return 2 * PI * r

    def diameter(r):
        return 2 * r
    '''
    main = '''
    import circle

    print("PI            :", circle.PI)
    print("Area          :", circle.area(5))
    print("Circumference :", circle.circumference(5))
    print("Diameter      :", circle.diameter(5))
    '''
    demo({"circle.py": circle, "main.py": main}, [("main.py",)])


@question(6, "Module with a prime-checking function")
def q6():
    main = '''
    import primes

    for n in (1, 2, 15, 17, 97):
        print(n, "->", primes.is_prime(n))
    '''
    demo({"primes.py": PRIMES, "main.py": main}, [("main.py",)], hide=("primes.py",))


@question(7, "Import a function with a member alias")
def q7():
    main = '''
    from primes import is_prime as check_prime   # rename on import

    print(check_prime(29))
    '''
    demo({"primes.py": PRIMES, "main.py": main}, [("main.py",)], hide=("primes.py",))


@question(8, "import module vs from module import name")
def q8():
    whole = '''
    import arithmetic

    print(arithmetic.add(1, 2))          # must use the module name as a prefix
    try:
        print(add(1, 2))                 # 'add' itself was never imported
    except NameError as err:
        print("NameError:", err)
    '''
    part = '''
    from arithmetic import add

    print(add(1, 2))                     # used directly, no prefix
    try:
        print(arithmetic.add(1, 2))      # the module name was never imported
    except NameError as err:
        print("NameError:", err)
    '''
    demo({"arithmetic.py": ARITHMETIC, "whole.py": whole, "part.py": part},
         [("whole.py",), ("part.py",)], hide=("arithmetic.py",))


@question(9, "Inspect sys.path")
def q9():
    print("Python looks for modules in these locations, in order:\n")
    for index, location in enumerate(sys.path):
        print(f"{index:>2}. {location or '(current directory)'}")


@question(10, "Program using two different modules")
def q10():
    main = '''
    import arithmetic
    import text_tools

    total = arithmetic.add(7, 8)
    print(text_tools.shout(f"total is {total}"))
    print("Vowels in 'programming':", text_tools.count_vowels("programming"))
    '''
    demo({"arithmetic.py": ARITHMETIC, "text_tools.py": TEXT_TOOLS, "main.py": main},
         [("main.py",)], hide=("arithmetic.py", "text_tools.py"))


# ======================================================================
#  B - PACKAGES (a package is a folder containing __init__.py)
# ======================================================================
CALCULATOR_MOD = '''
# utilities/calculator.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
'''

FORMATTING_MOD = '''
# utilities/formatting.py
def shout(text):
    return text.upper() + "!"

def title_line(text):
    return f"== {text.title()} =="
'''


@question(11, "Package 'utilities' with a calculator module")
def q11():
    main = '''
    from utilities import calculator

    print(calculator.add(2, 3), calculator.subtract(9, 4))
    '''
    demo({"utilities/__init__.py": "", "utilities/calculator.py": CALCULATOR_MOD,
          "main.py": main}, [("main.py",)])


@question(12, "Add a string-formatting module")
def q12():
    main = '''
    from utilities import calculator, formatting

    print(formatting.title_line("results"))
    print(calculator.add(2, 3))
    '''
    demo({"utilities/__init__.py": "", "utilities/calculator.py": CALCULATOR_MOD,
          "utilities/formatting.py": FORMATTING_MOD, "main.py": main},
         [("main.py",)], hide=("utilities/calculator.py",))


@question(13, "Import a function from a module in the package")
def q13():
    main = '''
    from utilities.calculator import add
    from utilities.formatting import shout

    print(add(10, 20), shout("done"))
    '''
    demo({"utilities/__init__.py": "", "utilities/calculator.py": CALCULATOR_MOD,
          "utilities/formatting.py": FORMATTING_MOD, "main.py": main},
         [("main.py",)], hide=("utilities/calculator.py", "utilities/formatting.py"))


@question(14, "Expose functions through __init__.py")
def q14():
    init = '''
    # utilities/__init__.py - choose what the package offers at the top level
    from .calculator import add, subtract
    from .formatting import shout

    __all__ = ["add", "subtract", "shout"]
    '''
    main = '''
    from utilities import add, shout     # no need to know the module names

    print(add(1, 2), shout("exposed"))
    '''
    demo({"utilities/__init__.py": init, "utilities/calculator.py": CALCULATOR_MOD,
          "utilities/formatting.py": FORMATTING_MOD, "main.py": main},
         [("main.py",)], hide=("utilities/calculator.py", "utilities/formatting.py"))


@question(15, "Package with two subpackages")
def q15():
    rect = '''
    def area(length, width):
        return length * width
    '''
    cube = '''
    def volume(side):
        return side ** 3
    '''
    main = '''
    from geometry.flat.rectangle import area
    from geometry.solid import cube

    print("Rectangle area:", area(4, 5))
    print("Cube volume   :", cube.volume(3))
    '''
    demo({"geometry/__init__.py": "", "geometry/flat/__init__.py": "",
          "geometry/flat/rectangle.py": rect, "geometry/solid/__init__.py": "",
          "geometry/solid/cube.py": cube, "main.py": main}, [("main.py",)])


SHOP_PRICING = '''
# shop/pricing.py
def apply_discount(price, percent):
    return round(price * (1 - percent / 100), 2)
'''


@question(16, "Absolute import inside a project")
def q16():
    cart = '''
    # shop/cart.py
    from shop.pricing import apply_discount    # absolute: starts at the top-level package

    def cart_total(prices, discount=0):
        return apply_discount(sum(prices), discount)
    '''
    main = '''
    from shop.cart import cart_total

    print("Total after 10% off:", cart_total([100, 250, 50], 10))
    '''
    demo({"shop/__init__.py": "", "shop/pricing.py": SHOP_PRICING,
          "shop/cart.py": cart, "main.py": main}, [("main.py",)], hide=("shop/pricing.py",))


@question(17, "Relative import between modules")
def q17():
    cart = '''
    # shop/cart.py
    from .pricing import apply_discount        # relative: "." means this package

    def cart_total(prices, discount=0):
        return apply_discount(sum(prices), discount)

    if __name__ == "__main__":
        print("cart.py demo:", cart_total([10, 20], 50))
    '''
    main = '''
    from shop.cart import cart_total

    print("Total:", cart_total([100, 250, 50], 10))
    '''
    demo({"shop/__init__.py": "", "shop/pricing.py": SHOP_PRICING,
          "shop/cart.py": cart, "main.py": main}, [("main.py",), ("-m", "shop.cart"),
          ("shop/cart.py",)], hide=("shop/pricing.py",))
    print("\nNote: run package modules with 'python -m package.module'. "
          "Running the file directly breaks relative imports (last error above).")


@question(18, "Student management package")
def q18():
    data = '''
    # student_mgmt/data.py - storing student records
    students = {}

    def add_student(roll, name, marks):
        students[roll] = {"name": name, "marks": marks}

    def get_student(roll):
        return students.get(roll)
    '''
    results = '''
    # student_mgmt/results.py - result calculations
    def total(marks):
        return sum(marks)

    def average(marks):
        return sum(marks) / len(marks)

    def grade(avg):
        for limit, letter in ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (40, "D")):
            if avg >= limit:
                return letter
        return "F"
    '''
    init = '''
    from .data import add_student, get_student
    from .results import total, average, grade
    '''
    main = '''
    import student_mgmt as sm

    sm.add_student(101, "Asha", [85, 92, 78])
    s = sm.get_student(101)
    avg = sm.average(s["marks"])
    print(s["name"], "| total:", sm.total(s["marks"]), "| avg:", round(avg, 2), "| grade:", sm.grade(avg))
    '''
    demo({"student_mgmt/__init__.py": init, "student_mgmt/data.py": data,
          "student_mgmt/results.py": results, "main.py": main}, [("main.py",)])


# ======================================================================
#  C - THE MAIN GUARD
# ======================================================================
@question(19, "Module with two functions and a guarded demo")
def q19():
    demo({"mathtools.py": MATHTOOLS}, [("-c", "import mathtools")])
    print("\n(Importing ran the top-level print but NOT the guarded demo.)")


@question(20, "Run the module directly")
def q20():
    demo({"mathtools.py": MATHTOOLS}, [("mathtools.py",)], hide=("mathtools.py",))
    print("\n(Run directly, __name__ is '__main__', so the demo section ran.)")


@question(21, "Import the module from another file")
def q21():
    consumer = '''
    import mathtools

    print("Imported. square(5) =", mathtools.square(5))
    '''
    demo({"mathtools.py": MATHTOOLS, "consumer.py": consumer}, [("consumer.py",)],
         hide=("mathtools.py",))
    print("\n(Top-level code runs on import; the guarded demo does not.)")


@question(22, "main() called through the main guard")
def q22():
    app = '''
    # greeter.py
    def greet(name):
        return f"Hello, {name}!"

    def main():
        print(greet("Asha"))
        print(greet("Ravi"))

    if __name__ == "__main__":
        main()
    '''
    demo({"greeter.py": app},
         [("greeter.py",), ("-c", "import greeter; print('imported quietly')")])


@question(23, "Module that is a utility AND a demo program")
def q23():
    textstats = '''
    # textstats.py
    import sys

    def word_count(text):
        return len(text.split())

    def vowel_count(text):
        return sum(1 for ch in text.lower() if ch in "aeiou")

    def main():
        text = " ".join(sys.argv[1:]) or "Modules make code reusable"
        print("Text :", text)
        print("Words:", word_count(text))
        print("Vowels:", vowel_count(text))

    if __name__ == "__main__":
        main()
    '''
    demo({"textstats.py": textstats},
         [("textstats.py",), ("textstats.py", "Python is fun to learn"),
          ("-c", "import textstats; print('As a utility:', textstats.word_count('one two three'))")])


# ======================================================================
#  D - STANDARD LIBRARY AND THIRD-PARTY PACKAGES
# ======================================================================
@question(24, "statistics: mean, median, mode")
def q24():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    print("Data  :", data)
    print("Mean  :", statistics.mean(data))
    print("Median:", statistics.median(data))
    print("Mode  :", statistics.mode(data))


@question(25, "datetime: current date")
def q25():
    today = date.today()
    print("Today        :", today)
    print("Formatted    :", today.strftime("%A, %d %B %Y"))
    print("Date and time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))


@question(26, "random: pick a random item")
def q26():
    fruits = ["apple", "banana", "cherry", "mango"]
    print("Options:", fruits)
    print("Random choice:", random.choice(fruits))


@question(27, "json: dictionary to JSON string")
def q27():
    person = {"name": "Asha", "age": 20, "skills": ["Python", "SQL"], "active": True}
    as_text = json.dumps(person, indent=2)
    print(as_text)
    print("Type:", type(as_text).__name__)
    print("Back to dict:", json.loads(as_text) == person)


@question(28, "Five standard-library modules")
def q28():
    import collections
    import math
    from pathlib import Path as P
    rows = [
        ("os", "Talk to the operating system (files, folders, env variables)", lambda: os.getcwd()),
        ("sys", "Interpreter details: arguments, module path, version", lambda: sys.version.split()[0]),
        ("math", "Mathematical functions and constants", lambda: math.factorial(5)),
        ("pathlib", "Object-oriented file paths", lambda: P("a") / "b" / "c.txt"),
        ("collections", "Specialised containers such as Counter and deque",
         lambda: collections.Counter("banana").most_common(1)),
    ]
    for name, purpose, example in rows:
        print(f"{name:<12}{purpose}")
        print(f"{'':<12}example result: {example()}")


@question(29, "Install a third-party package in a venv")
def q29():
    commands("PowerShell commands:", [
        "python -m venv .venv",
        ".venv\\Scripts\\Activate.ps1",
        "pip install requests",
        'python -c "import requests; print(requests.__version__)"',
    ])
    if confirm("\nRun it now in a temporary environment? (needs internet)"):
        venv = ensure_venv(".venv")
        in_venv(venv, "-m", "pip", "install", "requests")
        in_venv(venv, "-c", "import requests; print('requests', requests.__version__)")


@question(30, "Package location: inside vs outside a venv")
def q30():
    probe = "import sys, site; print('prefix       :', sys.prefix); print('site-packages:', site.getsitepackages()[-1])"
    print("Outside any virtual environment (your system Python):")
    run_cmd([sys.executable, "-c", probe], shown="python -c <probe>")
    print("\nInside a virtual environment:")
    in_venv(ensure_venv(".venv"), "-c", probe)
    print("\nEach environment has its own site-packages folder, so packages "
          "installed in one never appear in the other.")


# ======================================================================
#  E - PIP AND VIRTUAL ENVIRONMENTS
# ======================================================================
@question(31, "Create a virtual environment named .venv")
def q31():
    commands("PowerShell command:", ["python -m venv .venv"])
    venv = ensure_venv(".venv")
    print("\nCreated. Contents of .venv:")
    for item in sorted(p.name for p in venv.iterdir()):
        print("  ", item)


@question(32, "Activate the environment in PowerShell")
def q32():
    commands("PowerShell commands:", [
        ".venv\\Scripts\\Activate.ps1",
        "",
        "# If PowerShell blocks scripts, allow them for this window only:",
        "Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned",
        ".venv\\Scripts\\Activate.ps1",
    ])
    print("\nAfter activation the prompt starts with (.venv).")
    print("Activation changes your terminal session, so a Python script cannot do it for you.")


@question(33, "Verify the interpreter belongs to .venv")
def q33():
    commands("PowerShell checks:", ["where.exe python", "python -c \"import sys; print(sys.executable)\""])
    print("\nSame check run against the .venv interpreter:")
    in_venv(ensure_venv(".venv"), "-c",
            "import sys; print(sys.executable); print('Inside a venv:', sys.prefix != sys.base_prefix)")


@question(34, "Install a package in the active environment")
def q34():
    commands("PowerShell command (environment active):", ["pip install requests"])
    if confirm("\nRun it now in the temporary .venv? (needs internet)"):
        in_venv(ensure_venv(".venv"), "-m", "pip", "install", "requests")


@question(35, "Display installed packages (pip list)")
def q35():
    commands("PowerShell command:", ["pip list"])
    in_venv(ensure_venv(".venv"), "-m", "pip", "list")


@question(36, "Details of one installed package (pip show)")
def q36():
    commands("PowerShell command:", ["pip show pip"])
    in_venv(ensure_venv(".venv"), "-m", "pip", "show", "pip")


@question(37, "Save versions to requirements.txt")
def q37():
    commands("PowerShell command:", ["pip freeze > requirements.txt"])
    venv = ensure_venv(".venv")
    result = subprocess.run([str(venv_python(venv)), "-m", "pip", "freeze"],
                            capture_output=True, text=True, timeout=120)
    req = env_base() / "requirements.txt"
    req.write_text(result.stdout, encoding="utf-8")
    show_file(env_base(), "requirements.txt")
    if not result.stdout.strip():
        print("\n(Empty: pip freeze hides pip itself and nothing else is installed yet. "
              "After installing a package, it is listed here as name==version.)")


@question(38, "Second environment: compare packages")
def q38():
    first, second = ensure_venv(".venv"), ensure_venv(".venv2")
    a, b = venv_packages(first), venv_packages(second)
    print(".venv  packages:", sorted(a))
    print(".venv2 packages:", sorted(b))
    print("Only in .venv :", sorted(a - b) or "none")
    print("Only in .venv2:", sorted(b - a) or "none")
    if a == b:
        print("\nThe two fresh environments match. Install a package in one "
              "(Q34) and run this again to see a difference.")


@question(39, "Deactivate a virtual environment")
def q39():
    commands("PowerShell command:", ["deactivate"])
    print("\nThe (.venv) prefix disappears and 'python' points to the system Python again.")


@question(40, "Recreate the environment from requirements.txt")
def q40():
    base = env_base()
    req = base / "requirements.txt"
    if not req.exists() or not req.read_text().strip():
        req.write_text("requests\n", encoding="utf-8")
    show_file(base, "requirements.txt")
    commands("\nPowerShell commands:", [
        "Remove-Item -Recurse -Force .venv",
        "python -m venv .venv",
        ".venv\\Scripts\\Activate.ps1",
        "pip install -r requirements.txt",
    ])
    if confirm("\nRun the rebuild now in the temporary folder? (needs internet)"):
        shutil.rmtree(base / ".venv", ignore_errors=True)
        venv = ensure_venv(".venv")
        in_venv(venv, "-m", "pip", "install", "-r", str(req))
        in_venv(venv, "-m", "pip", "list")


# ======================================================================
#  F - PRACTICAL APPLICATION: CALCULATOR PROJECT
# ======================================================================
FLAT_OPERATIONS = '''
# operations.py - pure calculation logic (no input/print)
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b

OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}
'''

FLAT_UI = '''
# ui.py - everything the user sees and types
from operations import OPERATIONS

def run():
    symbol = input("Operator (+ - * /): ")
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print("Result:", OPERATIONS[symbol](a, b))
'''

FLAT_MAIN = '''
# main.py - entry point
from ui import run

run()
'''

CALC_OPERATIONS = '''
# calculator/operations.py - calculation logic only (no input() or print())
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}

def calculate(symbol, a, b):
    return OPERATIONS[symbol](a, b)
'''

CALC_VALIDATION = '''
# calculator/validation.py - checks input and raises clear errors
from .operations import OPERATIONS

def parse_number(text):
    try:
        return float(text)
    except ValueError:
        raise ValueError(f"'{text}' is not a valid number") from None

def validate_operator(symbol):
    if symbol not in OPERATIONS:
        raise ValueError(f"Unknown operator '{symbol}'. Use one of: {' '.join(OPERATIONS)}")
'''

CALC_HISTORY = '''
# calculator/history.py - remembers calculations while the program runs
_history = []

def record(expression, result):
    _history.append(f"{expression} = {result:g}")

def get_history():
    return list(_history)       # a copy, so callers cannot change it

def clear_history():
    _history.clear()
'''

CALC_UI = '''
# calculator/ui.py - the only module that uses input() and print()
from .operations import calculate
from .validation import parse_number, validate_operator
from .history import record, get_history

def show_history():
    entries = get_history()
    if not entries:
        print("No calculations yet.")
    for number, entry in enumerate(entries, start=1):
        print(f"  {number}. {entry}")

def run_calculator():
    print("Calculator  (h = history, q = quit)")
    while True:
        symbol = input("Operator (+ - * /): ").strip()
        if symbol == "q":
            print("Bye!")
            break
        if symbol == "h":
            show_history()
            continue
        try:
            validate_operator(symbol)
            a = parse_number(input("First number : "))
            b = parse_number(input("Second number: "))
            result = calculate(symbol, a, b)
        except ValueError as err:           # all problems are reported here
            print("Error:", err)
            continue
        expression = f"{a:g} {symbol} {b:g}"
        print(f"{expression} = {result:g}")
        record(expression, result)
'''

CALC_INIT = '''
from .operations import add, subtract, multiply, divide, calculate
from .history import record, get_history
'''

CALC_MAIN = '''
# main.py - application entry point
from calculator.ui import run_calculator

def main():
    run_calculator()

if __name__ == "__main__":
    main()
'''

CALC_FILES = {
    "calculator/__init__.py": CALC_INIT,
    "calculator/operations.py": CALC_OPERATIONS,
    "calculator/validation.py": CALC_VALIDATION,
    "calculator/history.py": CALC_HISTORY,
    "calculator/ui.py": CALC_UI,
    "main.py": CALC_MAIN,
}

SCRIPTED_SESSION = "+\n2\n3\n/\n10\n4\n/\n5\n0\nh\nq\n"
BAD_SESSION = "%\n+\nabc\n/\n8\n0\n*\n3\nx\nq\n"

GITIGNORE = '''
# Virtual environments
.venv/
venv/
env/

# Python cache files
__pycache__/
*.py[cod]

# Editor / OS files
.vscode/
.idea/
.DS_Store
Thumbs.db
'''


@question(41, "Split a calculator into three modules")
def q41():
    with workspace() as base:
        write_files(base, {"operations.py": FLAT_OPERATIONS, "ui.py": FLAT_UI, "main.py": FLAT_MAIN})
        for rel in ("operations.py", "ui.py", "main.py"):
            show_file(base, rel)
        run_cmd([sys.executable, "main.py"], cwd=base, stdin="*\n6\n7\n", shown="python main.py   (typing: * 6 7)")


@question(42, "Organize the modules inside a package")
def q42():
    with workspace() as base:
        write_files(base, CALC_FILES)
        print("Project layout:")
        print("  calculator/\n    __init__.py\n    operations.py\n    validation.py\n    history.py\n    ui.py\n  main.py")
        show_file(base, "calculator/__init__.py")
        run_cmd([sys.executable, "main.py"], cwd=base, stdin=SCRIPTED_SESSION,
                shown="python main.py   (scripted: + 2 3, / 10 4, history, quit)")


@question(43, "main() and the main guard in the entry point")
def q43():
    with workspace() as base:
        write_files(base, CALC_FILES)
        show_file(base, "main.py")
        run_cmd([sys.executable, "-c", "import main; print('Imported main - the calculator did NOT start')"],
                cwd=base, shown="python -c \"import main\"")
        run_cmd([sys.executable, "main.py"], cwd=base, stdin="q\n", shown="python main.py")


@question(44, "Virtual environment for the calculator")
def q44():
    commands("PowerShell commands (inside the calculator project folder):", [
        "python -m venv .venv",
        ".venv\\Scripts\\Activate.ps1",
        "python main.py",
    ])
    with workspace() as base:
        write_files(base, CALC_FILES)
        print("\n(creating .venv inside a temporary copy of the project...)")
        subprocess.run([sys.executable, "-m", "venv", str(base / ".venv")], capture_output=True, timeout=180)
        run_cmd([str(venv_python(base / ".venv")), "main.py"], cwd=base, stdin="*\n6\n7\nq\n",
                shown=".venv\\Scripts\\python main.py   (typing: * 6 7, quit)")


@question(45, "Add a .gitignore file")
def q45():
    with workspace() as base:
        write_files(base, {".gitignore": GITIGNORE})
        show_file(base, ".gitignore")
    print("\nThe first group keeps the virtual environment out of Git, the second keeps cache files out.")
    print("Anyone who clones the project rebuilds the environment from requirements.txt.")


@question(46, "Create requirements.txt for the project")
def q46():
    with workspace() as base:
        subprocess.run([sys.executable, "-m", "venv", str(base / ".venv")], capture_output=True, timeout=180)
        result = subprocess.run([str(venv_python(base / ".venv")), "-m", "pip", "freeze"],
                                capture_output=True, text=True, timeout=120)
        header = "# Project dependencies (generated with: pip freeze > requirements.txt)\n"
        (base / "requirements.txt").write_text(header + result.stdout, encoding="utf-8")
        show_file(base, "requirements.txt")
    print("\nThe calculator uses only the standard library, so nothing is listed yet. "
          "Install a package, then run 'pip freeze > requirements.txt' again.")


@question(47, "History module for previous calculations")
def q47():
    with workspace() as base:
        write_files(base, CALC_FILES)
        show_file(base, "calculator/history.py")
        run_cmd([sys.executable, "main.py"], cwd=base, stdin="+\n1\n2\n*\n3\n4\nh\nq\n",
                shown="python main.py   (typing: 1+2, 3*4, then h for history)")


@question(48, "Validation and error handling, separate from the UI")
def q48():
    with workspace() as base:
        write_files(base, CALC_FILES)
        show_file(base, "calculator/validation.py")
        run_cmd([sys.executable, "main.py"], cwd=base, stdin=BAD_SESSION,
                shown="python main.py   (bad operator, bad number, divide by zero)")
    print("\noperations.py and validation.py never call input() or print(); only ui.py does.")


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 58)
    print("   Modules, Packages, pip & Virtual Environments")
    print("=" * 58)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
    show_menu()
    while True:
        choice = input("\nQuestion number (m = menu, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 48.")
            continue
        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Q{number}: {title} ---")
        func()


if __name__ == "__main__":
    main()