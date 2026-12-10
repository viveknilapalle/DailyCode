# Day 15 — Modules, Packages and Virtual Environments

## 1. Introduction

As Python programs grow, placing all code in one file becomes difficult to maintain. A better approach is to divide a program into smaller, reusable files and organize related files into packages.

Python provides a module and package system that helps you:

- Organize code into separate files.
- Reuse functions, classes, and variables across files.
- Keep related functionality together.
- Avoid repeating code.
- Install and use third-party libraries.
- Maintain separate project dependencies with virtual environments.

This lesson covers modules, packages, import styles, creating your own modules, the `__name__` variable, standard-library and third-party packages, `pip`, and `venv`.

---

## 2. What Is a Module?

A **module** is a Python file that contains code such as functions, classes, variables, and executable statements.

A Python file ending in `.py` can generally be imported as a module.

For example, consider this file:

```text
calculator.py
```

Its contents:

```python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


PI = 3.14159
```

This file is a module named `calculator`.

The module name is normally the filename without the `.py` extension.

### 2.1 Why use modules?

Modules help you:

1. **Reuse code:** Write a function once and import it wherever needed.
2. **Organize code:** Keep related functions together.
3. **Improve readability:** Avoid very large files.
4. **Simplify maintenance:** Update one module instead of searching through a large program.
5. **Support collaboration:** Different developers can work on separate modules.

### 2.2 Importing a module

Python uses the `import` statement to load a module.

```python
import math

print(math.sqrt(25))
print(math.pi)
```

Output:

```text
5.0
3.141592653589793
```

The module name is used to access its members with dot notation.

General syntax:

```python
import module_name

module_name.member_name
```

### 2.3 Importing multiple modules

```python
import math
import random
import datetime
```

You can also import multiple modules in one statement:

```python
import math, random, datetime
```

For readability, separate import statements are generally preferred.

---

## 3. Different Import Styles

Python supports several ways to import modules and their members.

### 3.1 Import the complete module

```python
import math

result = math.sqrt(64)
print(result)
```

Advantages:
- Makes it clear where a function or value comes from.
- Avoids many naming conflicts.
- Keeps code readable in larger projects.

### 3.2 Import a specific member

Use `from` to import a particular function, class, or variable.

```python
from math import sqrt, pi

print(sqrt(64))
print(pi)
```

You can use the imported names directly without writing `math.`.

General syntax:

```python
from module_name import member_name
```

Importing specific members is useful when you need only a few items from a module.

### 3.3 Import with an alias

The `as` keyword assigns an alternative name to an imported module or member.

```python
import math as m

print(m.sqrt(81))
```

You can also alias a specific member:

```python
from math import factorial as fact

print(fact(5))
```

Aliases are useful for long module names or commonly accepted abbreviations.

### 3.4 Import all members using `*`

```python
from math import *

print(sqrt(25))
print(pi)
```

This imports names from a module into the current namespace, subject to the module's export rules.

However, wildcard imports are generally discouraged because:

- It may be unclear where a name came from.
- Names can overwrite existing names.
- It can create naming conflicts.
- It makes code harder to understand and maintain.

Prefer explicit imports.

### 3.5 Import style comparison

| Import style | Example | How to access |
|---|---|---|
| Complete module | `import math` | `math.sqrt(25)` |
| Specific member | `from math import sqrt` | `sqrt(25)` |
| Module alias | `import math as m` | `m.sqrt(25)` |
| Member alias | `from math import sqrt as s` | `s(25)` |
| Wildcard | `from math import *` | `sqrt(25)` |

### 3.6 Importing modules from the standard library

Python includes many modules that can be imported without installing additional packages.

Examples:

```python
import math
import random
import os
import sys
import pathlib
import datetime
import json
import statistics
```

These modules provide functionality for mathematics, random values, operating-system interaction, dates, JSON, and statistics.

---

## 4. What Is a Package?

A **package** is a way to organize related Python modules into a directory hierarchy.

A package helps group modules that belong to the same area of functionality.

For example:

```text
my_project/
│
├── main.py
│
└── utilities/
    ├── __init__.py
    ├── calculator.py
    ├── formatting.py
    └── validation.py
```

Here:
- `utilities` is a package.
- `calculator.py`, `formatting.py`, and `validation.py` are modules.
- `__init__.py` marks the directory as a regular Python package and can contain package initialization code.

### 4.1 Package vs module

| Module | Package |
|---|---|
| Usually a single `.py` file | Usually a directory containing modules or subpackages |
| Holds related Python code | Organizes related modules |
| Example: `calculator.py` | Example: `utilities/` |
| Imported by module name | Imported using package paths |

A package can contain other packages, called subpackages.

### 4.2 The role of `__init__.py`

A common package structure includes an `__init__.py` file:

```text
utilities/
├── __init__.py
├── calculator.py
└── formatting.py
```

The file can be empty:

```python
# __init__.py
```

It can also contain initialization code or expose selected package members.

Example:

```python
# utilities/__init__.py

from .calculator import add, subtract
```

Now users may be able to import those names from the package:

```python
from utilities import add, subtract

print(add(10, 20))
```

The leading dot in `.calculator` means the module is being imported relative to the current package.

**Important:** Modern Python also supports namespace packages, which can work without `__init__.py`. However, an `__init__.py` file remains a common and useful choice for ordinary project packages.

---

## 5. Creating Your Own Module

You can create your own module by placing reusable Python code in a separate `.py` file.

### 5.1 Example project structure

```text
MyProject/
│
├── main.py
└── calculator.py
```

### 5.2 Create `calculator.py`

```python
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
```

This module contains reusable calculator operations.

### 5.3 Create `main.py`

```python
import calculator

print(calculator.add(10, 20))
print(calculator.subtract(20, 5))
print(calculator.multiply(4, 5))
print(calculator.divide(20, 4))
```

Run the program from the project directory:

```bash
python main.py
```

Python can find `calculator.py` because it is in the same directory as `main.py`.

### 5.4 Import selected functions

You can also write:

```python
from calculator import add, subtract

print(add(10, 20))
print(subtract(20, 5))
```

### 5.5 Create another module

Add a file called `display.py`:

```python
def show_result(operation, result):
    print(f"{operation}: {result}")
```

Use it in `main.py`:

```python
from calculator import add
from display import show_result

result = add(10, 20)

show_result("Addition", result)
```

This demonstrates how a program can be divided into modules based on responsibility.

---

## 6. Importing From Packages

Suppose your project has this structure:

```text
MyProject/
│
├── main.py
│
└── utilities/
    ├── __init__.py
    ├── calculator.py
    └── display.py
```

### 6.1 Import a module from a package

In `main.py`:

```python
from utilities import calculator

result = calculator.add(10, 20)
print(result)
```

### 6.2 Import a specific member

```python
from utilities.calculator import add, subtract

print(add(10, 20))
print(subtract(20, 5))
```

### 6.3 Import a module with an alias

```python
import utilities.calculator as calc

print(calc.add(10, 20))
```

### 6.4 Absolute imports

An absolute import specifies the package path from the import root.

```python
from utilities.calculator import add
```

Absolute imports are often easier to understand in larger applications because the import path clearly identifies the module.

### 6.5 Relative imports

Relative imports use dots to refer to modules within the current package.

Example structure:

```text
MyProject/
└── utilities/
    ├── __init__.py
    ├── calculator.py
    └── display.py
```

Inside `display.py`:

```python
from .calculator import add
```

The single dot means the current package.

Other relative import forms include:

```python
from . import calculator
from ..common import formatting
```

- `.` refers to the current package.
- `..` refers to the parent package.

Relative imports are generally used within packages. A file executed directly as a standalone script may not have the package context required for relative imports.

---

## 7. The `if __name__ == "__main__":` Statement

### 7.1 Understanding `__name__`

Python automatically creates a special variable called `__name__` for each module.

Its value depends on how the module is being used.

- When a Python file is executed directly, its `__name__` value is `"__main__"`.
- When a Python file is imported as a module, its `__name__` is normally the module's name.

### 7.2 Example without the main guard

Create `calculator.py`:

```python
def add(a, b):
    return a + b


print("Calculator module loaded")
```

Now create `main.py`:

```python
import calculator

print(calculator.add(10, 20))
```

When you run:

```bash
python main.py
```

Output:

```text
Calculator module loaded
30
```

The print statement in `calculator.py` runs during import.

This may be undesirable when the module is intended to provide reusable functions.

### 7.3 Using the main guard

Update `calculator.py`:

```python
def add(a, b):
    return a + b


if __name__ == "__main__":
    print("Calculator module executed directly")
    print(add(10, 20))
```

Now consider two situations.

**Situation 1: Execute the module directly**

```bash
python calculator.py
```

Output:

```text
Calculator module executed directly
30
```

**Situation 2: Import the module**

```python
import calculator

print(calculator.add(10, 20))
```

Output:

```text
30
```

The code inside the main guard does not execute during import.

### 7.4 Why use the main guard?

It allows a Python file to serve two purposes:

1. Provide reusable functions or classes when imported.
2. Run a demonstration, test, or application entry point when executed directly.

This is especially useful for modules that need to be both reusable and executable.

### 7.5 Recommended structure

```python
def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def main():
    """Run the calculator demonstration."""
    print(add(10, 20))
    print(subtract(20, 5))


if __name__ == "__main__":
    main()
```

Keeping the application entry point inside a `main()` function makes the file easier to organize and test.

---

## 8. Standard-Library vs Third-Party Packages

Python libraries can be broadly grouped into standard-library modules and third-party packages.

### 8.1 Standard library

The **Python standard library** is the collection of modules distributed with Python.

You generally do not need to install these modules separately.

Examples:

| Module | Purpose |
|---|---|
| `math` | Mathematical functions |
| `random` | Pseudorandom values and selections |
| `datetime` | Date and time operations |
| `os` | Operating-system interfaces |
| `sys` | Python runtime and interpreter information |
| `pathlib` | Object-oriented filesystem paths |
| `json` | JSON encoding and decoding |
| `csv` | CSV file reading and writing |
| `statistics` | Basic statistical calculations |
| `re` | Regular expressions |
| `collections` | Specialized container types |

Example:

```python
import statistics

marks = [80, 90, 75, 85, 95]

print(statistics.mean(marks))
print(statistics.median(marks))
```

No separate installation is normally required for `statistics`.

### 8.2 Third-party packages

Third-party packages are developed and distributed separately from the Python standard library.

They are commonly installed using `pip`.

Examples:

| Package | Purpose |
|---|---|
| `requests` | HTTP requests |
| `numpy` | Numerical computing |
| `pandas` | Data analysis and manipulation |
| `matplotlib` | Data visualization |
| `scikit-learn` | Machine learning |
| `Django` | Web application development |
| `Flask` | Web application development |
| `streamlit` | Data applications |
| `pytest` | Testing |

Example:

```python
import pandas as pd

data = {
    "name": ["Amit", "Neha", "Rahul"],
    "marks": [85, 92, 78]
}

df = pd.DataFrame(data)

print(df)
```

This example requires the third-party `pandas` package to be installed in the active Python environment.

### 8.3 Comparison

| Standard library | Third-party package |
|---|---|
| Distributed with Python | Installed separately |
| Usually available without `pip install` | Commonly installed using `pip` |
| Maintained as part of Python's standard library | Maintained by external projects or communities |
| Examples: `math`, `json`, `pathlib` | Examples: `pandas`, `requests`, `Django` |

**Important:** Some packages have dependencies of their own. Installing a package may install additional packages required for it to work.

---

## 9. What Is `pip`?

`pip` is Python's package installer. It is commonly used to install, upgrade, and uninstall third-party Python packages.

### 9.1 Check Python version

```bash
python --version
```

On some systems, the command may be:

```bash
python3 --version
```

### 9.2 Check pip version

```bash
python -m pip --version
```

Using `python -m pip` helps ensure that pip runs through the Python interpreter selected by the `python` command.

### 9.3 Install a package

```bash
python -m pip install requests
```

This installs the `requests` package into the environment associated with that Python interpreter.

### 9.4 Install a specific version

```bash
python -m pip install requests==2.32.3
```

The `==` operator specifies an exact version.

### 9.5 Upgrade a package

```bash
python -m pip install --upgrade requests
```

This asks pip to upgrade the installed package to a newer compatible version.

### 9.6 Uninstall a package

```bash
python -m pip uninstall requests
```

Pip normally asks for confirmation before uninstalling.

### 9.7 List installed packages

```bash
python -m pip list
```

This displays installed packages and their versions in the active environment.

### 9.8 Show package information

```bash
python -m pip show requests
```

This displays information such as:
- Package name.
- Version.
- Installation location.
- Dependencies.

### 9.9 Save installed packages to a file

```bash
python -m pip freeze
```

This displays installed packages in a requirements-file format.

To save the output:

```bash
python -m pip freeze > requirements.txt
```

Example `requirements.txt`:

```text
requests==2.32.3
numpy==2.1.0
pandas==2.2.3
```

The versions shown here are illustrative. Your file should contain the versions installed in your environment.

### 9.10 Install packages from `requirements.txt`

```bash
python -m pip install -r requirements.txt
```

This tells pip to install the packages listed in the file.

A requirements file helps another developer recreate the project's Python dependencies.

### 9.11 Useful pip commands

| Command | Purpose |
|---|---|
| `python -m pip --version` | Check pip version |
| `python -m pip install package` | Install a package |
| `python -m pip install package==version` | Install a specified version |
| `python -m pip install --upgrade package` | Upgrade a package |
| `python -m pip uninstall package` | Uninstall a package |
| `python -m pip list` | List installed packages |
| `python -m pip show package` | Display package details |
| `python -m pip freeze` | List installed packages with versions |
| `python -m pip freeze > requirements.txt` | Save package versions |
| `python -m pip install -r requirements.txt` | Install dependencies from a file |

---

## 10. Virtual Environments

### 10.1 What is a virtual environment?

A **virtual environment** is an isolated Python environment associated with a project.

It allows each project to maintain its own installed packages and dependency versions.

For example:

- Project A may require Django 4.2.
- Project B may require Django 5.2.
- Project C may not use Django at all.

Installing every package globally can create dependency conflicts. Virtual environments help keep project dependencies separate.

### 10.2 Why use virtual environments?

1. **Dependency isolation:** Each project can have its own packages.
2. **Version control:** Projects can use different versions of the same package.
3. **Cleaner Python installation:** Avoid installing every project dependency globally.
4. **Reproducibility:** A project can document dependencies in `requirements.txt`.
5. **Simpler maintenance:** Packages for one project do not normally affect another project's environment.

### 10.3 The `venv` module

Python provides the built-in `venv` module to create virtual environments.

You do not normally need to install `venv` separately.

### 10.4 Create a virtual environment

First, open the project directory:

```bash
cd MyProject
```

Create an environment named `.venv`:

```bash
python -m venv .venv
```

This creates a directory structure similar to:

```text
MyProject/
│
├── .venv/
│   ├── Include/
│   ├── Lib/
│   ├── Scripts/
│   └── pyvenv.cfg
│
└── main.py
```

The exact internal structure can differ by operating system and Python implementation.

### 10.5 Activate the environment on Windows

**Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

After successful activation, the terminal prompt commonly displays the environment name:

```text
(.venv) PS D:\MyProject>
```

The prefix indicates that the virtual environment is active.

### 10.6 PowerShell execution-policy issue

Sometimes PowerShell blocks activation scripts.

You may see an error indicating that script execution is disabled.

One option is to allow scripts for the current PowerShell process only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again:

```powershell
.venv\Scripts\Activate.ps1
```

This process-scoped setting applies only to the current PowerShell session. Follow your organization's or system administrator's policy on managed machines.

### 10.7 Activate on Linux or macOS

```bash
source .venv/bin/activate
```

### 10.8 Install packages inside the environment

After activation:

```bash
python -m pip install requests
```

The package is installed in the active virtual environment rather than the general Python environment.

Check installed packages:

```bash
python -m pip list
```

### 10.9 Verify the active Python interpreter

Run:

```bash
python -c "import sys; print(sys.executable)"
```

The displayed path should point to the Python executable inside `.venv`.

On Windows, it may look similar to:

```text
D:\MyProject\.venv\Scripts\python.exe
```

This is a useful way to check whether the intended environment is active.

### 10.10 Deactivate the environment

When finished:

```bash
deactivate
```

The environment is deactivated, and the terminal returns to the normal Python environment.

Deactivation does not delete the virtual environment or its installed packages.

### 10.11 Delete a virtual environment

A virtual environment is generally just a directory. After deactivating it, you can remove the `.venv` directory if it is no longer required.

On PowerShell:

```powershell
Remove-Item -Recurse -Force .venv
```

On Linux or macOS:

```bash
rm -rf .venv
```

Be careful when using recursive deletion commands. Confirm the target directory before executing them.

---

## 11. Complete Virtual Environment Workflow

A typical project workflow is:

### Step 1: Create a project directory

```bash
mkdir MyProject
cd MyProject
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate it

PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Upgrade pip (optional but useful)

```bash
python -m pip install --upgrade pip
```

### Step 5: Install required packages

```bash
python -m pip install requests
```

### Step 6: Create your Python files

```text
MyProject/
├── .venv/
├── main.py
└── requirements.txt
```

### Step 7: Save dependencies

```bash
python -m pip freeze > requirements.txt
```

### Step 8: Run the application

```bash
python main.py
```

### Step 9: Deactivate the environment

```bash
deactivate
```

---

## 12. Project Structure and `.gitignore`

The virtual environment contains installed packages and interpreter files. It can become large and should generally not be committed to a Git repository.

A common project structure is:

```text
MyProject/
│
├── .venv/
├── .gitignore
├── requirements.txt
├── main.py
│
└── utilities/
    ├── __init__.py
    ├── calculator.py
    └── display.py
```

A basic `.gitignore` file:

```gitignore
# Virtual environments
.venv/
venv/
env/

# Python cache files
__pycache__/
*.py[cod]

# Environment variables and secrets
.env
```

The `.venv` directory is recreated on another machine using the Python version and dependency instructions documented by the project.

The `requirements.txt` file records dependencies, not the virtual environment itself.

---

## 13. Import Search Path and Common Import Problems

### 13.1 How Python finds modules

When you import a module, Python searches locations in its module search path.

You can inspect this path using:

```python
import sys

for path in sys.path:
    print(path)
```

`sys.path` is a list of locations Python checks when searching for modules.

It commonly includes:
- The directory associated with the running script.
- Locations configured by the Python environment.
- Standard-library directories.
- Installed package directories.

The exact entries depend on how Python is launched and configured.

### 13.2 `ModuleNotFoundError`

Example:

```python
import pandas
```

If pandas is not installed in the active environment, Python may raise:

```text
ModuleNotFoundError: No module named 'pandas'
```

Possible checks:

1. Is the package installed?
2. Is the correct virtual environment active?
3. Was the package installed using the same Python interpreter?
4. Is the import name correct?

Check the interpreter:

```bash
python -c "import sys; print(sys.executable)"
```

Check the package:

```bash
python -m pip show pandas
```

If required, install it in the active environment:

```bash
python -m pip install pandas
```

### 13.3 Naming conflicts

Avoid naming your own files after standard-library modules or commonly used third-party packages.

Problematic examples:

```text
random.py
math.py
json.py
statistics.py
```

If your project contains a file named `random.py`, then:

```python
import random
```

may import your file instead of the standard-library module.

This can lead to confusing errors.

Use descriptive names such as:

```text
number_generator.py
math_operations.py
json_handler.py
```

### 13.4 Circular imports

A circular import occurs when two modules depend on each other during import.

For example:

```text
module_a.py imports module_b.py
module_b.py imports module_a.py
```

Circular imports can cause partially initialized module errors or other confusing behavior.

Ways to reduce the risk:

- Keep module responsibilities clear.
- Avoid unnecessary dependencies between modules.
- Move shared functionality into a separate module.
- Import inside a function only when there is a justified need.

A well-organized project usually has dependencies flowing in a clear direction.

---

## 14. Practical Program — Split a Calculator Into Multiple Modules

### 14.1 Problem statement

Create a calculator application using multiple Python modules.

The application should:
- Perform addition, subtraction, multiplication, and division.
- Keep calculation logic separate from user interaction.
- Keep output formatting separate from calculation logic.
- Use a main entry point.
- Run inside a virtual environment.

### 14.2 Suggested directory structure

```text
ModularCalculator/
│
├── .venv/
├── .gitignore
├── requirements.txt
│
├── main.py
│
└── calculator/
    ├── __init__.py
    ├── operations.py
    └── display.py
```

### 14.3 Responsibilities of each file

| File | Responsibility |
|---|---|
| `main.py` | Application entry point and menu |
| `calculator/__init__.py` | Package initialization and optional public imports |
| `calculator/operations.py` | Mathematical operations |
| `calculator/display.py` | Display results and messages |
| `.venv/` | Isolated Python environment |
| `requirements.txt` | Project dependency list |

### 14.4 `operations.py`

Implement reusable functions for:

- Addition.
- Subtraction.
- Multiplication.
- Division.
- Division-by-zero handling.

Keep input and print statements out of this module. Its main responsibility should be calculation.

### 14.5 `display.py`

Implement functions for:

- Displaying the calculator menu.
- Displaying a result.
- Displaying an error or message.

This module should focus on presentation rather than calculation.

### 14.6 `__init__.py`

Decide which functions should be exposed as the package's convenient public interface.

For example, you may re-export selected operations from `operations.py`.

### 14.7 `main.py`

The main file should:

1. Import the required package functions.
2. Display a menu.
3. Ask the user to select an operation.
4. Accept numeric inputs.
5. Call the appropriate operation.
6. Display the result.
7. Handle invalid selections and invalid numeric input.
8. Repeat until the user chooses to exit.

Place the application startup code inside a `main()` function and call it through:

```python
if __name__ == "__main__":
    main()
```

### 14.8 Environment setup

From the `ModularCalculator` directory, create the environment:

```bash
python -m venv .venv
```

Activate it using PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

The calculator uses only the Python standard library, so it does not require third-party packages. You can still create and use a virtual environment to practise isolated project execution.

Save the current environment's installed packages if your project has dependencies:

```bash
python -m pip freeze > requirements.txt
```

For a standard-library-only project, the file may be empty.

### 14.9 Run the project

From the project root directory:

```bash
python main.py
```

Run it from the project root so the package import path resolves as expected.

### 14.10 Expected interaction

Your calculator may behave like this:

```text
========== CALCULATOR ==========
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Enter your choice: 1

Enter first number: 20
Enter second number: 10

Result: 30
```

The exact menu design is up to you.

### 14.11 Additional improvements

After the basic version works:

- Add modulus and power operations.
- Add input validation.
- Add a calculation history module.
- Add a function to clear or display history.
- Improve exception handling.
- Add docstrings to every public function.
- Add tests for the operation functions.
- Make the menu reusable.
- Keep the calculation module independent of the user interface.

Build the calculator in small steps. First make the operations module work, then add display functions, and finally connect everything through `main.py`.

---

## 15. Common Mistakes

### 15.1 Using the wrong module name

If the file is:

```text
calculator.py
```

Import it as:

```python
import calculator
```

Do not include the `.py` extension:

```python
# import calculator.py  # Invalid syntax
```

### 15.2 Running a package module from the wrong directory

If the project structure is:

```text
MyProject/
├── main.py
└── utilities/
    ├── __init__.py
    └── calculator.py
```

Run the application from `MyProject`:

```bash
python main.py
```

This makes the intended package root available for imports.

### 15.3 Forgetting to activate the virtual environment

If you install a package without activating the intended environment, it may be installed into another Python environment.

Verify the interpreter:

```bash
python -c "import sys; print(sys.executable)"
```

### 15.4 Using `pip` from a different interpreter

Prefer:

```bash
python -m pip install package_name
```

This connects pip to the Python interpreter selected by `python`.

### 15.5 Importing everything with `*`

Avoid:

```python
from math import *
```

Prefer:

```python
import math
```

or:

```python
from math import sqrt, pi
```

### 15.6 Forgetting the main guard

Without:

```python
if __name__ == "__main__":
```

top-level statements in a module execute when the module is imported.

Keep demonstration or application-startup code inside the guard when it should run only during direct execution.

### 15.7 Committing the virtual environment

Do not normally commit `.venv/` to Git. Commit dependency information such as `requirements.txt` instead.

### 15.8 Naming files after standard-library modules

Avoid filenames such as `random.py`, `json.py`, and `math.py`, because they can shadow the corresponding modules.

---

## 16. Best Practices

1. Give each module a clear responsibility.
2. Keep related functions and classes together.
3. Use meaningful module and package names.
4. Prefer explicit imports over wildcard imports.
5. Use absolute imports when they make package paths clearer.
6. Use relative imports within packages when appropriate.
7. Keep executable startup logic inside a `main()` function.
8. Use the `__main__` guard for code that should run only when a module is executed directly.
9. Create a separate virtual environment for each project.
10. Use `python -m pip` to install packages into the intended interpreter environment.
11. Record third-party dependencies in `requirements.txt`.
12. Exclude virtual environments and cache files from version control.
13. Avoid circular imports and unnecessary module dependencies.
14. Avoid naming your files after standard-library or third-party modules.
15. Keep calculation logic separate from user input and output.

---

## 17. Independent Practice Questions

Write your solutions in `practice.py` or create additional files and folders when the question requires them. These are questions only; implement them independently.

### A. Modules and imports

1. Create a module named `arithmetic.py` containing functions for addition, subtraction, multiplication, and division.
2. Import the complete `arithmetic` module into another Python file and call each function.
3. Import only two selected functions from a module.
4. Import the `math` module using an alias and calculate the square root of a number.
5. Create a module containing a constant and three related functions.
6. Create a module that contains a function for checking whether a number is prime.
7. Import a function from your own module using a member alias.
8. Demonstrate the difference between importing a complete module and importing one of its functions.
9. Inspect the `sys.path` list and print each search location.
10. Create a small program that uses functions from two different modules.

### B. Packages

11. Create a package named `utilities` containing a calculator module.
12. Add a second module for string formatting.
13. Import a function from a module inside the package.
14. Use `__init__.py` to expose selected functions from your package.
15. Create a package with two subpackages, each containing at least one module.
16. Demonstrate an absolute import inside your project.
17. Create two modules in the same package and use a relative import between them.
18. Design a package for student management with separate modules for student data and result calculations.

### C. `if __name__ == "__main__":`

19. Create a module with two reusable functions and a demonstration section protected by the main guard.
20. Execute that module directly and observe its output.
21. Import that module from another file and observe which statements execute.
22. Create a `main()` function and call it using the main guard.
23. Create a module that can be used both as an importable utility and as a standalone demonstration program.

### D. Standard library and third-party packages

24. Use `statistics` to calculate mean, median, and mode for a collection of values.
25. Use `datetime` to display the current date.
26. Use `random` to select a random item from a list.
27. Use `json` to convert a dictionary into a JSON string.
28. Identify five standard-library modules and describe their purposes.
29. Install a third-party package in a virtual environment and import it.
30. Compare the package installation location inside and outside a virtual environment.

### E. `pip` and virtual environments

31. Create a virtual environment named `.venv`.
32. Activate the environment in PowerShell.
33. Verify that the active Python interpreter belongs to `.venv`.
34. Install a third-party package in the active environment.
35. Display the installed packages using pip.
36. Display the details of one installed package.
37. Save installed package versions to `requirements.txt`.
38. Create a second virtual environment and compare its installed packages with the first.
39. Deactivate a virtual environment.
40. Recreate an environment and install dependencies using `requirements.txt`.

### F. Practical application

41. Split a calculator into at least three modules.
42. Organize the calculator modules inside a package.
43. Add a `main()` function and a main guard to the application entry point.
44. Create and activate a virtual environment for the calculator.
45. Add a `.gitignore` file that excludes the virtual environment and Python cache files.
46. Create a `requirements.txt` file for the project.
47. Add a history module that stores previous calculations during program execution.
48. Add validation and error handling without mixing calculation logic with user-interface code.

---

## 18. Interview and Revision Questions

1. What is a Python module?
2. What is a Python package?
3. What is the difference between a module and a package?
4. What is the purpose of `import`?
5. What is the difference between `import module` and `from module import member`?
6. What does the `as` keyword do in an import statement?
7. Why are wildcard imports generally discouraged?
8. What is `__init__.py`?
9. Are packages required to contain `__init__.py` in modern Python?
10. What is an absolute import?
11. What is a relative import?
12. What does a single dot mean in a relative import?
13. What does a double dot mean in a relative import?
14. What is the purpose of `__name__`?
15. What is the value of `__name__` when a module is executed directly?
16. What is the value of `__name__` when a module is imported?
17. Why do we use `if __name__ == "__main__":`?
18. What is the Python standard library?
19. Give five examples of standard-library modules.
20. What is a third-party package?
21. What is `pip`?
22. How do you install a package using pip?
23. Why is `python -m pip` often preferred over calling `pip` directly?
24. What does `pip freeze` do?
25. What is `requirements.txt`?
26. How do you install packages from a requirements file?
27. What is a virtual environment?
28. Why should each project have its own virtual environment?
29. What is the purpose of Python's `venv` module?
30. How do you create a virtual environment?
31. How do you activate a virtual environment in Windows PowerShell?
32. How do you activate a virtual environment on Linux?
33. How do you verify which Python interpreter is active?
34. What does `deactivate` do?
35. Why should `.venv` generally not be committed to Git?
36. What is `sys.path`?
37. What causes `ModuleNotFoundError`?
38. What is a circular import?
39. Why should you avoid naming your files after standard-library modules?
40. How would you organize a calculator application using modules and packages?

---

## 19. Quick Summary

| Concept | Key point |
|---|---|
| Module | A Python file containing reusable code |
| Package | A directory structure used to organize related modules |
| `import` | Imports a module |
| `from ... import ...` | Imports selected members |
| `as` | Creates an alias |
| `__init__.py` | Package initialization file commonly used in regular packages |
| Absolute import | Imports using a package path from the import root |
| Relative import | Imports relative to the current package |
| `__name__` | Special variable identifying how a module is being used |
| Main guard | Runs selected code only when the file is executed directly |
| Standard library | Modules distributed with Python |
| Third-party package | Separately distributed package installed when needed |
| `pip` | Python package installer |
| `requirements.txt` | File listing project dependencies |
| `venv` | Built-in module for creating virtual environments |
| `.venv` | Common directory name for a project's virtual environment |
| `sys.path` | List of locations Python searches for modules |

The central idea of Day 15 is to organize Python programs into reusable modules and packages, understand how imports work, and isolate each project's dependencies with virtual environments. These practices become essential as you move from small scripts to larger applications.
