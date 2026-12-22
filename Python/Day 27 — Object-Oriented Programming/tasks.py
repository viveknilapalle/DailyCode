"""
oop_projects.py
---------------
Twelve object-oriented programming mini projects.

   1. Student class                      7. Library management
   2. Bank account                       8. Abstract payment system
   3. Employee and Manager (inheritance) 9. Operator overloading (Vector)
   4. Class and static methods           10. Shopping cart
   5. Product inventory (composition)    11. Employee salary system (polymorphism)
   6. Shape polymorphism                 12. Expense tracker (mini project)

Each task has a short scripted demo (including the error cases) and, where it makes
sense, an interactive part. Run the file, type a task number (1-12), 'm' for the
menu, or 0 to quit. Needs Python 3.8 or newer.

Design notes
  - Money uses Decimal (never float) and is limited to two decimal places.
  - Task 5 and Task 10 share one Product class (name, price, stock).
  - The abstract Employee of Task 11 is called PayrollEmployee so that it does not
    clash with the concrete Employee of Task 3 in this single file.
  - No real card numbers, PINs or credentials are used anywhere (see Task 8).
"""

import math
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from itertools import count

# ======================================================================
#  SHARED HELPERS
# ======================================================================
TASKS = {}  # {number: (title, function)}


def task(number, title):
    def register(func):
        TASKS[number] = (title, func)
        return func
    return register


class InvalidAmountError(ValueError):
    """A money amount is not a valid positive number with at most two decimals."""


def to_money(value, *, name="Amount", allow_zero=False):
    """Convert text or a number to a Decimal with 2 decimal places, or raise InvalidAmountError."""
    if isinstance(value, bool):
        raise InvalidAmountError(f"{name} must be a number")
    try:
        amount = Decimal(str(value).strip())
    except InvalidOperation:
        raise InvalidAmountError(f"{name} must be a number (got {value!r})") from None
    if not amount.is_finite():
        raise InvalidAmountError(f"{name} must be a finite number")
    if amount < 0 or (amount == 0 and not allow_zero):
        raise InvalidAmountError(f"{name} must be {'zero or more' if allow_zero else 'greater than zero'}")
    if amount != amount.quantize(Decimal("0.01")):
        raise InvalidAmountError(f"{name} can have at most 2 decimal places")
    return amount.quantize(Decimal("0.01"))


def money(value):
    return f"{value:,.2f}"


def clean_name(value, what="Name", max_length=60):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{what} cannot be empty")
    value = " ".join(value.split())
    if len(value) > max_length:
        raise ValueError(f"{what} cannot be longer than {max_length} characters")
    return value


def whole_number(value, what, low=0, high=None):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{what} must be a whole number")
    if value < low or (high is not None and value > high):
        raise ValueError(f"{what} must be {'between ' + str(low) + ' and ' + str(high) if high is not None else 'at least ' + str(low)}")
    return value


def ask_text(prompt, default=None):
    text = input(prompt).strip()
    return text or default


def ask_int(prompt, low=None, high=None, default=None):
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        try:
            number = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number.")
            continue
        if (low is not None and number < low) or (high is not None and number > high):
            print(f"  Please enter a number from {low} to {high}.")
            continue
        return number


def attempt(label, action):
    """Run action(); print its result or the error it raises (used by the scripted demos)."""
    try:
        result = action()
        print(f"  OK     {label}" + (f" -> {result}" if result is not None else ""))
    except Exception as err:                      # demo helper: show every kind of error
        print(f"  ERROR  {label} -> {type(err).__name__}: {err}")


# ======================================================================
#  TASK 1 - STUDENT CLASS
# ======================================================================
class Student:
    """A student with a name, roll number and marks (0-100) in several subjects."""

    MIN_MARK, MAX_MARK = 0, 100

    def __init__(self, name, roll_number, marks=None):
        self.name = clean_name(name)
        self.roll_number = whole_number(roll_number, "Roll number", low=1)
        self._marks = {}
        for subject, mark in (marks or {}).items():
            self.add_mark(subject, mark)

    @property
    def marks(self):
        return dict(self._marks)                # a copy, so outside code cannot bypass validation

    def add_mark(self, subject, mark):
        subject = clean_name(subject, "Subject", 40)
        if isinstance(mark, bool) or not isinstance(mark, (int, float)) or not math.isfinite(mark):
            raise ValueError(f"Mark for {subject} must be a number")
        if not self.MIN_MARK <= mark <= self.MAX_MARK:
            raise ValueError(f"Mark for {subject} must be between {self.MIN_MARK} and {self.MAX_MARK} (got {mark})")
        self._marks[subject] = mark

    def total_marks(self):
        return sum(self._marks.values())

    def average_marks(self):
        """Average mark, or None when no marks have been recorded yet."""
        return self.total_marks() / len(self._marks) if self._marks else None

    def details(self):
        lines = [f"Name       : {self.name}", f"Roll number: {self.roll_number}"]
        for subject, mark in self._marks.items():
            lines.append(f"  {subject:<14}{mark:>6g}")
        average = self.average_marks()
        lines.append(f"Total      : {self.total_marks():g} out of {len(self._marks) * self.MAX_MARK}")
        lines.append(f"Average    : {average:.2f}" if average is not None else "Average    : n/a (no marks yet)")
        return "\n".join(lines)

    def display(self):
        print(self.details())

    def __repr__(self):
        return f"Student(name={self.name!r}, roll_number={self.roll_number}, subjects={len(self._marks)})"


@task(1, "Student class")
def task1():
    student = Student("Asha Rao", 101, {"Maths": 88, "Physics": 92.5, "English": 79})
    student.display()
    print("\nValidation:")
    attempt("add_mark('Chemistry', 105)", lambda: student.add_mark("Chemistry", 105))
    attempt("add_mark('Chemistry', -3)", lambda: student.add_mark("Chemistry", -3))
    attempt("add_mark('Chemistry', 'A')", lambda: student.add_mark("Chemistry", "A"))
    attempt("Student('', 5)", lambda: Student("", 5))
    attempt("Student('Ravi', 0)", lambda: Student("Ravi", 0))
    attempt("student.marks['Maths'] = 100 (a copy)", lambda: student.marks.update(Maths=100) or student.marks["Maths"])
    print("\nCreate your own student (blank name to skip):")
    name = ask_text("Name: ")
    if not name:
        return
    try:
        own = Student(name, ask_int("Roll number: ", low=1))
    except ValueError as err:
        print("Error:", err)
        return
    print("Enter marks as 'Subject mark' (for example: Maths 85). Blank line to finish.")
    while True:
        line = input("  > ").strip()
        if not line:
            break
        subject, _, mark_text = line.rpartition(" ")
        try:
            own.add_mark(subject, float(mark_text))
        except ValueError as err:
            print("   ", err)
    print()
    own.display()


# ======================================================================
#  TASK 2 - BANK ACCOUNT
# ======================================================================
class InsufficientFundsError(Exception):
    """A withdrawal is larger than the available balance."""


class BankAccount:
    def __init__(self, holder, account_number, opening_balance=0):
        self.holder = clean_name(holder, "Account holder")
        number = str(account_number).strip()
        if not re.fullmatch(r"[A-Za-z0-9-]{4,20}", number):
            raise ValueError("Account number must be 4-20 letters, digits or hyphens")
        self._account_number = number
        self._balance = to_money(opening_balance, name="Opening balance", allow_zero=True)
        self._transactions = []                  # (time, kind, amount, balance after)
        if self._balance:
            self._record("opening", self._balance)

    @property
    def balance(self):                           # read-only: there is no setter
        return self._balance

    @property
    def account_number(self):
        return self._account_number

    @property
    def masked_number(self):
        return "*" * max(0, len(self._account_number) - 4) + self._account_number[-4:]

    def _record(self, kind, amount):
        self._transactions.append((datetime.now().strftime("%H:%M:%S"), kind, amount, self._balance))

    def deposit(self, amount):
        amount = to_money(amount, name="Deposit")
        self._balance += amount
        self._record("deposit", amount)
        return self._balance

    def withdraw(self, amount):
        amount = to_money(amount, name="Withdrawal")
        if amount > self._balance:
            raise InsufficientFundsError(f"Cannot withdraw {money(amount)}; available balance is {money(self._balance)}")
        self._balance -= amount
        self._record("withdrawal", amount)
        return self._balance

    def statement(self):
        lines = [f"{'Time':<10}{'Type':<12}{'Amount':>12}{'Balance':>14}"]
        lines += [f"{t:<10}{kind:<12}{money(a):>12}{money(b):>14}" for t, kind, a, b in self._transactions]
        return "\n".join(lines)

    def __repr__(self):
        return f"BankAccount(holder={self.holder!r}, account={self.masked_number}, balance={money(self._balance)})"


@task(2, "Bank account")
def task2():
    account = BankAccount("Asha Rao", "ACC-10045678", 1000)
    print(account)
    print("\nScripted transactions:")
    attempt("deposit(500)", lambda: money(account.deposit(500)))
    attempt("withdraw(200.50)", lambda: money(account.withdraw("200.50")))
    attempt("deposit(-50)", lambda: account.deposit(-50))
    attempt("withdraw(0)", lambda: account.withdraw(0))
    attempt("withdraw(5000)", lambda: account.withdraw(5000))
    attempt("deposit(10.255)", lambda: account.deposit("10.255"))
    attempt("deposit('abc')", lambda: account.deposit("abc"))
    attempt("account.balance = 1000000", lambda: setattr(account, "balance", 1000000))
    print(f"\nBalance is still {money(account.balance)}\n")
    print(account.statement())
    print("\nYour turn: d = deposit, w = withdraw, b = balance, s = statement, q = quit")
    while True:
        choice = input("bank> ").strip().lower()
        try:
            if choice == "q" or not choice:
                break
            if choice == "d":
                print("  New balance:", money(account.deposit(input("  Amount: "))))
            elif choice == "w":
                print("  New balance:", money(account.withdraw(input("  Amount: "))))
            elif choice == "b":
                print("  Balance:", money(account.balance))
            elif choice == "s":
                print(account.statement())
            else:
                print("  Choose d, w, b, s or q.")
        except (InvalidAmountError, InsufficientFundsError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 3 - EMPLOYEE AND MANAGER
# ======================================================================
class Employee:
    """Common information for every employee."""

    def __init__(self, name, employee_id, monthly_salary):
        self.name = clean_name(name)
        self.employee_id = clean_name(employee_id, "Employee ID", 20)
        self.monthly_salary = to_money(monthly_salary, name="Monthly salary")

    def details(self):
        return f"{self.employee_id}: {self.name} | salary {money(self.monthly_salary)}"

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r}, {self.employee_id!r})"


class Manager(Employee):
    """An employee who also leads a department and a team."""

    def __init__(self, name, employee_id, monthly_salary, department):
        super().__init__(name, employee_id, monthly_salary)          # reuse the parent's setup and validation
        self.department = clean_name(department, "Department")
        self.team = []

    def add_team_member(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("A team member must be an Employee")
        if employee is self:
            raise ValueError("A manager cannot manage themselves")
        if employee not in self.team:
            self.team.append(employee)

    def details(self):                                               # overrides Employee.details()
        base = super().details()                                     # start from the parent's text
        names = ", ".join(member.name for member in self.team) or "no team members yet"
        return f"{base} | MANAGER of {self.department} | team: {names}"


@task(3, "Employee and Manager (inheritance, super())")
def task3():
    asha = Employee("Asha Rao", "E101", 45000)
    ravi = Employee("Ravi Kumar", "E102", 38000)
    boss = Manager("Meena Iyer", "M001", 90000, "Engineering")
    boss.add_team_member(asha)
    boss.add_team_member(ravi)
    print("Each object answers details() in its own way (polymorphism):")
    for person in (asha, ravi, boss):
        print("  ", person.details())
    print("\nChecks:")
    print("   isinstance(boss, Employee):", isinstance(boss, Employee), "| issubclass(Manager, Employee):", issubclass(Manager, Employee))
    print("   Method resolution order:", " -> ".join(c.__name__ for c in Manager.__mro__))
    attempt("add_team_member('Bob')", lambda: boss.add_team_member("Bob"))
    attempt("boss.add_team_member(boss)", lambda: boss.add_team_member(boss))
    attempt("Manager('X', 'M2', -5, 'HR')", lambda: Manager("X", "M2", -5, "HR"))
    attempt("Manager('X', 'M2', 1000, '')", lambda: Manager("X", "M2", 1000, ""))


# ======================================================================
#  TASK 4 - CLASS AND STATIC METHODS
# ======================================================================
class Temperature:
    ABSOLUTE_ZERO_C = -273.15

    def __init__(self, celsius):
        if isinstance(celsius, bool) or not isinstance(celsius, (int, float)) or not math.isfinite(celsius):
            raise TypeError("Temperature must be a finite number")
        if not self.is_above_absolute_zero(celsius):
            raise ValueError(f"{celsius} C is not above absolute zero ({self.ABSOLUTE_ZERO_C} C)")
        self.celsius = celsius

    def to_fahrenheit(self):                              # instance method: uses self.celsius
        return self.celsius * 9 / 5 + 32

    @classmethod
    def from_fahrenheit(cls, fahrenheit):                 # class method: an alternative constructor
        return cls((fahrenheit - 32) * 5 / 9)

    @staticmethod
    def is_above_absolute_zero(celsius):                  # static method: needs neither self nor cls
        return celsius > Temperature.ABSOLUTE_ZERO_C

    def __repr__(self):
        return f"Temperature({self.celsius:g} C = {self.to_fahrenheit():.2f} F)"


@task(4, "Class and static methods (Temperature)")
def task4():
    boiling = Temperature(100)
    print("Instance method  :", boiling, "->", boiling.to_fahrenheit(), "F")
    body = Temperature.from_fahrenheit(98.6)
    print("Class method     : from_fahrenheit(98.6) ->", body)
    print("Static method    : is_above_absolute_zero(-100) =", Temperature.is_above_absolute_zero(-100),
          "| (-300) =", Temperature.is_above_absolute_zero(-300))
    print("Without an object: Temperature.is_above_absolute_zero(0) =", Temperature.is_above_absolute_zero(0))
    attempt("Temperature(-300)", lambda: Temperature(-300))
    attempt("Temperature.from_fahrenheit(-500)", lambda: Temperature.from_fahrenheit(-500))
    attempt("Temperature('hot')", lambda: Temperature("hot"))
    print("\nConvert your own (blank to stop). Use 'c 25' for Celsius or 'f 77' for Fahrenheit:")
    while True:
        line = input("temp> ").strip().lower().split()
        if not line:
            break
        try:
            if len(line) != 2 or line[0] not in ("c", "f"):
                raise ValueError("type c or f, then a number")
            value = float(line[1])
            result = Temperature(value) if line[0] == "c" else Temperature.from_fahrenheit(value)
            print("  ", result)
        except (ValueError, TypeError) as err:
            print("   Error:", err)


# ======================================================================
#  TASK 5 - PRODUCT INVENTORY (also used by Task 10)
# ======================================================================
class Product:
    """A sellable item: name, unit price and the number in stock."""

    def __init__(self, name, price, stock=0):
        self.name = clean_name(name, "Product name")
        self.price = to_money(price, name="Price")
        self._stock = 0
        self.stock = stock

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, quantity):
        self._stock = whole_number(quantity, "Stock", low=0)

    @property
    def value(self):
        return self.price * self._stock

    def __repr__(self):
        return f"Product({self.name!r}, price={money(self.price)}, stock={self._stock})"


class InventoryError(Exception):
    pass


class Inventory:
    """Owns a collection of Product objects (composition: the products live inside the inventory)."""

    def __init__(self):
        self._products = {}                      # lower-case name -> Product

    def __len__(self):
        return len(self._products)

    def __iter__(self):
        return iter(sorted(self._products.values(), key=lambda p: p.name.lower()))

    def add_product(self, product):
        key = product.name.lower()
        if key in self._products:
            raise InventoryError(f"'{product.name}' is already in the inventory (use update_stock)")
        self._products[key] = product

    def _get(self, name):
        try:
            return self._products[name.strip().lower()]
        except KeyError:
            raise InventoryError(f"No product named '{name}'") from None

    def update_stock(self, name, quantity):
        self._get(name).stock = quantity

    def remove_product(self, name):
        product = self._get(name)
        del self._products[product.name.lower()]
        return product

    def search(self, term):
        term = term.strip().lower()
        return [p for p in self if term in p.name.lower()]

    def total_value(self):
        return sum((p.value for p in self), Decimal("0.00"))

    def report(self):
        if not self._products:
            return "(the inventory is empty)"
        lines = [f"{'Product':<16}{'Price':>10}{'Stock':>7}{'Value':>12}"]
        lines += [f"{p.name:<16}{money(p.price):>10}{p.stock:>7}{money(p.value):>12}" for p in self]
        lines.append(f"{'Total value':<33}{money(self.total_value()):>12}")
        return "\n".join(lines)


@task(5, "Product inventory (composition)")
def task5():
    inventory = Inventory()
    for name, price, stock in (("Pen", "10", 100), ("Notebook", "45.50", 40), ("Backpack", "799", 8), ("Pencil", "5", 250)):
        inventory.add_product(Product(name, price, stock))
    print(inventory.report())
    print("\nScripted operations:")
    attempt("add duplicate 'pen'", lambda: inventory.add_product(Product("pen", 12, 5)))
    attempt("update_stock('Pen', 80)", lambda: inventory.update_stock("Pen", 80))
    attempt("update_stock('Pen', -4)", lambda: inventory.update_stock("Pen", -4))
    attempt("update_stock('Laptop', 5)", lambda: inventory.update_stock("Laptop", 5))
    attempt("search('pen')", lambda: [p.name for p in inventory.search("pen")])
    attempt("remove_product('Pencil')", lambda: inventory.remove_product("Pencil"))
    attempt("Product('Bad', 'free')", lambda: Product("Bad", "free"))
    print("\n" + inventory.report())
    print("\nYour turn: a = add, u = update stock, r = remove, s = search, l = list, q = quit")
    while True:
        choice = input("inventory> ").strip().lower()
        try:
            if choice in ("q", ""):
                break
            if choice == "a":
                inventory.add_product(Product(input("  Name: "), input("  Price: "), ask_int("  Stock: ", low=0)))
            elif choice == "u":
                inventory.update_stock(input("  Name: "), ask_int("  New stock: ", low=0))
            elif choice == "r":
                print("  Removed:", inventory.remove_product(input("  Name: ")).name)
            elif choice == "s":
                print("  ", [repr(p) for p in inventory.search(input("  Search for: "))] or "no matches")
            elif choice == "l":
                print(inventory.report())
            else:
                print("  Choose a, u, r, s, l or q.")
        except (InventoryError, ValueError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 6 - SHAPE POLYMORPHISM
# ======================================================================
def positive_number(value, what):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{what} must be a positive number (got {value!r})")
    return value


class Shape(ABC):
    @abstractmethod
    def area(self):
        """Every concrete shape must provide its own area."""

    def describe(self):
        return f"{type(self).__name__:<10} area = {self.area():>9.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = positive_number(radius, "Radius")

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = positive_number(width, "Width")
        self.height = positive_number(height, "Height")

    def area(self):
        return self.width * self.height


class Triangle(Shape):
    """Defined by its three side lengths; the area uses Heron's formula."""

    def __init__(self, a, b, c):
        sides = sorted((positive_number(a, "Side a"), positive_number(b, "Side b"), positive_number(c, "Side c")))
        if sides[0] + sides[1] <= sides[2]:
            raise ValueError(f"Sides {a}, {b}, {c} cannot form a triangle")
        self.a, self.b, self.c = a, b, c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))


@task(6, "Shape polymorphism")
def task6():
    shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 4, 5), Circle(1.5), Rectangle(2.5, 2.5)]
    print("One loop, many shapes (each class supplies its own area()):")
    for shape in shapes:
        print("  ", shape.describe())
    print(f"\nTotal area: {sum(s.area() for s in shapes):.2f}")
    biggest = max(shapes, key=lambda s: s.area())
    print(f"Largest   : {type(biggest).__name__} ({biggest.area():.2f})")
    attempt("Shape()", lambda: Shape())
    attempt("Circle(-2)", lambda: Circle(-2))
    attempt("Triangle(1, 2, 10)", lambda: Triangle(1, 2, 10))
    print("\nAdd your own: 'circle 3', 'rectangle 2 5' or 'triangle 3 4 5' (blank to stop):")
    while True:
        parts = input("shape> ").strip().lower().split()
        if not parts:
            break
        kinds = {"circle": Circle, "rectangle": Rectangle, "triangle": Triangle}
        try:
            if parts[0] not in kinds:
                raise ValueError("choose circle, rectangle or triangle")
            shape = kinds[parts[0]](*[float(p) for p in parts[1:]])
            shapes.append(shape)
            print("  added:", shape.describe(), f"| total of {len(shapes)} shapes: {sum(s.area() for s in shapes):.2f}")
        except (ValueError, TypeError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 7 - LIBRARY MANAGEMENT
# ======================================================================
class LibraryError(Exception):
    pass


class Book:
    """A book knows who currently holds it (or None)."""

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = clean_name(title, "Title", 100)
        self.author = clean_name(author, "Author", 60)
        self._borrower = None

    @property
    def borrower(self):
        return self._borrower

    @property
    def is_available(self):
        return self._borrower is None

    def __repr__(self):
        status = "available" if self.is_available else f"borrowed by {self._borrower.name}"
        return f"{self.book_id} '{self.title}' by {self.author} [{status}]"


class Member:
    """A member knows which books they currently hold."""

    MAX_LOANS = 3

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = clean_name(name)
        self._borrowed = []

    @property
    def borrowed_books(self):
        return tuple(self._borrowed)

    def __repr__(self):
        return f"{self.member_id} {self.name} ({len(self._borrowed)}/{self.MAX_LOANS} books)"


class Library:
    """Owns the books and members, and is the ONLY place that links them (so both sides stay consistent)."""

    def __init__(self, name):
        self.name = name
        self._books, self._members = {}, {}
        self._book_numbers, self._member_numbers = count(1), count(1)

    def add_book(self, title, author):
        book = Book(f"B{next(self._book_numbers)}", title, author)
        self._books[book.book_id] = book
        return book

    def register_member(self, name):
        member = Member(f"M{next(self._member_numbers)}", name)
        self._members[member.member_id] = member
        return member

    def _find(self, collection, key, what):
        try:
            return collection[key.strip().upper()]
        except KeyError:
            raise LibraryError(f"No {what} with ID '{key}'") from None

    def borrow_book(self, member_id, book_id):
        member = self._find(self._members, member_id, "member")
        book = self._find(self._books, book_id, "book")
        if not book.is_available:
            raise LibraryError(f"'{book.title}' is already borrowed by {book.borrower.name}")
        if len(member._borrowed) >= Member.MAX_LOANS:
            raise LibraryError(f"{member.name} already has the maximum of {Member.MAX_LOANS} books")
        book._borrower = member
        member._borrowed.append(book)
        return book

    def return_book(self, member_id, book_id):
        member = self._find(self._members, member_id, "member")
        book = self._find(self._books, book_id, "book")
        if book.is_available:
            raise LibraryError(f"'{book.title}' is not currently borrowed")
        if book.borrower is not member:
            raise LibraryError(f"'{book.title}' was borrowed by {book.borrower.name}, not {member.name}")
        book._borrower = None
        member._borrowed.remove(book)
        return book

    def books(self):
        return list(self._books.values())

    def members(self):
        return list(self._members.values())


@task(7, "Library management")
def task7():
    library = Library("City Library")
    for title, author in (("Python Basics", "A. Rao"), ("Data Science", "M. Iyer"), ("Clean Code", "R. Martin"), ("Algorithms", "T. Cormen")):
        library.add_book(title, author)
    asha, ravi = library.register_member("Asha"), library.register_member("Ravi")
    print("Design: the Library owns books and members; a Book references its borrower and a Member references")
    print("their books. Only Library.borrow_book/return_book change those links, so they cannot disagree.\n")
    print("Scripted actions:")
    attempt("Asha borrows B1", lambda: library.borrow_book("M1", "B1"))
    attempt("Ravi borrows B1 (taken)", lambda: library.borrow_book("M2", "B1"))
    attempt("Ravi returns B2 (never borrowed)", lambda: library.return_book("M2", "B2"))
    attempt("Ravi returns B1 (Asha has it)", lambda: library.return_book("M2", "B1"))
    attempt("Asha returns B1", lambda: library.return_book("M1", "B1"))
    attempt("Ravi borrows B1", lambda: library.borrow_book("M2", "B1"))
    attempt("Asha borrows B9 (no such book)", lambda: library.borrow_book("M1", "B9"))
    for book_id in ("B2", "B3", "B4"):
        attempt(f"Asha borrows {book_id}", lambda b=book_id: library.borrow_book("M1", b))
    print("\nCurrent state:")
    for book in library.books():
        print("  ", book)
    for member in library.members():
        print("  ", member, [b.title for b in member.borrowed_books])
    print("\nYour turn: b = borrow, r = return, a = add book, m = register member, l = list, q = quit")
    while True:
        choice = input("library> ").strip().lower()
        try:
            if choice in ("q", ""):
                break
            if choice == "b":
                print("  Borrowed:", library.borrow_book(input("  Member ID: "), input("  Book ID: ")))
            elif choice == "r":
                print("  Returned:", library.return_book(input("  Member ID: "), input("  Book ID: ")))
            elif choice == "a":
                print("  Added:", library.add_book(input("  Title: "), input("  Author: ")))
            elif choice == "m":
                print("  Registered:", library.register_member(input("  Name: ")))
            elif choice == "l":
                for item in library.books() + library.members():
                    print("  ", item)
            else:
                print("  Choose b, r, a, m, l or q.")
        except (LibraryError, ValueError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 8 - ABSTRACT PAYMENT SYSTEM
# ======================================================================
class PaymentError(Exception):
    pass


@dataclass(frozen=True)
class PaymentResult:
    success: bool
    method: str
    amount: Decimal
    reference: str
    message: str


class Payment(ABC):
    """Base class: every payment type must implement pay(). No real credentials are ever stored."""

    _references = count(1)

    @property
    @abstractmethod
    def method_name(self):
        """Human-readable name of the payment method."""

    @abstractmethod
    def pay(self, amount):
        """Attempt to pay `amount`; return a PaymentResult."""

    def _result(self, success, amount, message):
        return PaymentResult(success, self.method_name, amount, f"PAY-{next(Payment._references):04d}", message)


class CashPayment(Payment):
    def __init__(self, cash_given):
        self.cash_given = to_money(cash_given, name="Cash given")

    @property
    def method_name(self):
        return "Cash"

    def pay(self, amount):
        amount = to_money(amount)
        if self.cash_given < amount:
            return self._result(False, amount, f"Not enough cash: short by {money(amount - self.cash_given)}")
        return self._result(True, amount, f"Paid. Change returned: {money(self.cash_given - amount)}")


class CardPayment(Payment):
    """Uses a harmless demo token such as 'tok_demo_0001'; a real card number is rejected on purpose."""

    def __init__(self, cardholder, token="tok_demo_0001", limit="50000"):
        self.cardholder = clean_name(cardholder, "Cardholder")
        token = str(token).strip()
        if re.fullmatch(r"[0-9][0-9 -]{11,22}", token):
            raise ValueError("That looks like a real card number. Never enter one in a practice program; use a demo token.")
        if not re.fullmatch(r"tok_[A-Za-z0-9_]{4,30}", token):
            raise ValueError("Use a demo token such as tok_demo_0001")
        self.token = token
        self.limit = to_money(limit, name="Limit")

    @property
    def method_name(self):
        return "Card"

    def pay(self, amount):
        amount = to_money(amount)
        if amount > self.limit:
            return self._result(False, amount, f"Declined: above the demo limit of {money(self.limit)}")
        return self._result(True, amount, f"Approved for {self.cardholder} (token {self.token})")


class UPIPayment(Payment):
    def __init__(self, upi_id):
        upi_id = str(upi_id).strip()
        if not re.fullmatch(r"[A-Za-z0-9._-]{2,40}@[A-Za-z][A-Za-z0-9]{1,20}", upi_id):
            raise ValueError("UPI ID must look like name@bank")
        self.upi_id = upi_id

    @property
    def method_name(self):
        return "UPI"

    def pay(self, amount):
        amount = to_money(amount)
        return self._result(True, amount, f"Payment request sent to {self.upi_id} (simulated)")


def process_payment(payment, amount):
    """One function for every payment type: it only relies on the Payment interface."""
    if not isinstance(payment, Payment):
        raise TypeError("process_payment needs a Payment object")
    try:
        result = payment.pay(amount)
    except InvalidAmountError as err:
        result = PaymentResult(False, payment.method_name, Decimal("0.00"), "-", f"Rejected: {err}")
        print(f"  [FAILED ] {result.reference:<8} {result.method:<5} {'-':>10}  {result.message}")
        return result
    status = "SUCCESS" if result.success else "FAILED "
    print(f"  [{status}] {result.reference} {result.method:<5} {money(result.amount):>10}  {result.message}")
    return result


@task(8, "Abstract payment system")
def task8():
    attempt("Payment()", lambda: Payment())
    print("\nProcessing different payment objects with the same function:")
    payments = [CashPayment(1000), CashPayment(100), CardPayment("Asha Rao"), UPIPayment("asha.rao@examplebank")]
    for payment in payments:
        process_payment(payment, 450)
    print("\nEdge cases:")
    process_payment(CardPayment("Ravi"), 60000)
    process_payment(UPIPayment("ravi@examplebank"), -5)
    attempt("CardPayment('Asha', '4111 1111 1111 1111')", lambda: CardPayment("Asha", "4111 1111 1111 1111"))
    attempt("UPIPayment('not-an-id')", lambda: UPIPayment("not-an-id"))
    print("\nTry a payment (blank method to stop). Card payments use a demo token; never type a real card number.")
    while True:
        method = input("method (cash/card/upi)> ").strip().lower()
        if not method:
            break
        try:
            if method == "cash":
                payment = CashPayment(input("  Cash given: "))
            elif method == "card":
                holder = input("  Cardholder name: ")
                token = ask_text("  Demo token (Enter = tok_demo_0001): ", "tok_demo_0001")
                payment = CardPayment(holder, token)
            elif method == "upi":
                payment = UPIPayment(input("  UPI ID (for example name@bank): "))
            else:
                print("  Choose cash, card or upi.")
                continue
            process_payment(payment, input("  Amount to pay: "))
        except (ValueError, PaymentError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 9 - OPERATOR OVERLOADING
# ======================================================================
class Vector:
    """An immutable 2-D vector."""

    __slots__ = ("x", "y")

    def __init__(self, x, y):
        for value in (x, y):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                raise TypeError(f"Coordinates must be finite numbers (got {value!r})")
        object.__setattr__(self, "x", x)
        object.__setattr__(self, "y", y)

    def __setattr__(self, name, value):
        raise AttributeError("Vector objects are immutable")

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented                    # lets Python raise a clear TypeError (or try other.__radd__)
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented                    # comparing with a non-Vector ends up as False
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))                # needed because __eq__ is defined


def parse_vector(text):
    parts = text.replace(",", " ").split()
    if len(parts) != 2:
        raise ValueError("enter exactly two numbers, for example: 3 4")
    return Vector(*[float(p) for p in parts])


@task(9, "Operator overloading (Vector)")
def task9():
    a, b = Vector(1, 2), Vector(3.5, -1)
    print("repr        :", a, "|", b, "| in a list:", [a, b])
    print("a + b       :", a + b)
    print("a == Vector(1, 2):", a == Vector(1, 2), "| a == b:", a == b, "| 1 == 1.0 style:", Vector(1, 2) == Vector(1.0, 2.0))
    print("\nIncompatible types:")
    attempt("a + 5", lambda: a + 5)
    attempt("a + (1, 2)", lambda: a + (1, 2))
    attempt("a + 'x'", lambda: a + "x")
    attempt("5 + a", lambda: 5 + a)
    attempt("a == (1, 2)", lambda: a == (1, 2))
    attempt("a == 'Vector(1, 2)'", lambda: a == "Vector(1, 2)")
    attempt("a != None", lambda: a != None)             # noqa: E711
    attempt("Vector('1', 2)", lambda: Vector("1", 2))
    attempt("Vector(float('nan'), 0)", lambda: Vector(float("nan"), 0))
    attempt("a.x = 99", lambda: setattr(a, "x", 99))
    attempt("set of equal vectors", lambda: len({Vector(1, 2), Vector(1, 2), Vector(2, 1)}))
    print("\nYour turn: enter two vectors as 'x y' (blank to stop).")
    while True:
        first = input("first  vector> ").strip()
        if not first:
            break
        try:
            v1 = parse_vector(first)
            v2 = parse_vector(input("second vector> "))
            print(f"  {v1} + {v2} = {v1 + v2} | equal: {v1 == v2}")
        except (TypeError, ValueError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 10 - SHOPPING CART
# ======================================================================
class CartItem:
    MAX_QUANTITY = 99

    def __init__(self, product, quantity=1):
        if not isinstance(product, Product):
            raise TypeError("A cart item needs a Product")
        self.product = product
        self._quantity = 0
        self.quantity = quantity

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        self._quantity = whole_number(value, "Quantity", low=1, high=self.MAX_QUANTITY)

    @property
    def subtotal(self):
        return self.product.price * self._quantity


class ShoppingCart:
    def __init__(self):
        self._items = {}

    def __len__(self):
        return len(self._items)

    def items(self):
        return list(self._items.values())

    def _get(self, name):
        try:
            return self._items[name.strip().lower()]
        except KeyError:
            raise KeyError(f"'{name}' is not in the cart") from None

    def add_item(self, product, quantity=1):
        key = product.name.lower()
        if key in self._items:
            self._items[key].quantity = self._items[key].quantity + quantity    # re-validated by the setter
        else:
            self._items[key] = CartItem(product, quantity)

    def remove_item(self, name):
        item = self._get(name)
        del self._items[item.product.name.lower()]
        return item

    def update_quantity(self, name, quantity):
        self._get(name).quantity = quantity

    def total(self):
        return sum((item.subtotal for item in self._items.values()), Decimal("0.00"))

    def receipt(self):
        if not self._items:
            return "(the cart is empty)"
        lines = [f"{'Item':<14}{'Price':>9}{'Qty':>5}{'Subtotal':>12}"]
        lines += [f"{i.product.name:<14}{money(i.product.price):>9}{i.quantity:>5}{money(i.subtotal):>12}" for i in self._items.values()]
        lines.append(f"{'Total':<28}{money(self.total()):>12}")
        return "\n".join(lines)


CATALOG = [Product("Pen", "10", 500), Product("Notebook", "45.50", 200), Product("Backpack", "799", 30), Product("Mouse", "450", 60)]


@task(10, "Shopping cart")
def task10():
    cart = ShoppingCart()
    print("Scripted actions:")
    attempt("add 2 Pen", lambda: cart.add_item(CATALOG[0], 2))
    attempt("add 1 Backpack", lambda: cart.add_item(CATALOG[2], 1))
    attempt("add 3 more Pen (merges)", lambda: cart.add_item(CATALOG[0], 3))
    attempt("add 0 Mouse", lambda: cart.add_item(CATALOG[3], 0))
    attempt("add -2 Mouse", lambda: cart.add_item(CATALOG[3], -2))
    attempt("add 2.5 Mouse", lambda: cart.add_item(CATALOG[3], 2.5))
    attempt("add 100 Notebook", lambda: cart.add_item(CATALOG[1], 100))
    attempt("update Backpack to 2", lambda: cart.update_quantity("Backpack", 2))
    attempt("update Backpack to 0", lambda: cart.update_quantity("backpack", 0))
    attempt("remove Mouse (not in cart)", lambda: cart.remove_item("Mouse"))
    print("\n" + cart.receipt())
    print("\nYour turn: a = add, u = update, r = remove, v = view, q = quit")
    print("Catalog:", ", ".join(f"{p.name} ({money(p.price)})" for p in CATALOG))
    while True:
        choice = input("cart> ").strip().lower()
        try:
            if choice in ("q", ""):
                break
            if choice == "v":
                print(cart.receipt())
                continue
            if choice not in ("a", "u", "r"):
                print("  Choose a, u, r, v or q.")
                continue
            name = input("  Product name: ").strip()
            if choice == "a":
                product = next((p for p in CATALOG if p.name.lower() == name.lower()), None)
                if product is None:
                    raise KeyError(f"'{name}' is not in the catalog")
                cart.add_item(product, ask_int("  Quantity: ", default=1))
            elif choice == "u":
                cart.update_quantity(name, ask_int("  New quantity: "))
            else:
                cart.remove_item(name)
            print(cart.receipt())
        except (KeyError, ValueError, TypeError) as err:
            print("  Error:", err.args[0] if err.args else err)


# ======================================================================
#  TASK 11 - EMPLOYEE SALARY SYSTEM (polymorphism)
# ======================================================================
class PayrollEmployee(ABC):
    """The abstract Employee: every kind of employee calculates its own monthly salary."""

    def __init__(self, name):
        self.name = clean_name(name)

    @property
    def kind(self):
        return type(self).__name__.replace("Employee", "")

    @abstractmethod
    def calculate_salary(self):
        """Return the monthly salary as a Decimal."""

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r})"


class FullTimeEmployee(PayrollEmployee):
    def __init__(self, name, monthly_salary, bonus=0):
        super().__init__(name)
        self.monthly_salary = to_money(monthly_salary, name="Monthly salary")
        self.bonus = to_money(bonus, name="Bonus", allow_zero=True)

    def calculate_salary(self):
        return self.monthly_salary + self.bonus


class PartTimeEmployee(PayrollEmployee):
    STANDARD_HOURS, OVERTIME_MULTIPLIER = Decimal("80"), Decimal("1.5")

    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name)
        self.hourly_rate = to_money(hourly_rate, name="Hourly rate")
        hours = Decimal(str(hours_worked))
        if not hours.is_finite() or hours < 0 or hours > 250:
            raise ValueError("Hours worked must be between 0 and 250")
        self.hours_worked = hours

    def calculate_salary(self):
        regular = min(self.hours_worked, self.STANDARD_HOURS)
        overtime = max(self.hours_worked - self.STANDARD_HOURS, Decimal("0"))
        pay = regular * self.hourly_rate + overtime * self.hourly_rate * self.OVERTIME_MULTIPLIER
        return pay.quantize(Decimal("0.01"))


class ContractEmployee(PayrollEmployee):
    def __init__(self, name, fee_per_project, projects_completed):
        super().__init__(name)
        self.fee_per_project = to_money(fee_per_project, name="Fee per project")
        self.projects_completed = whole_number(projects_completed, "Projects completed", low=0, high=50)

    def calculate_salary(self):
        return self.fee_per_project * self.projects_completed


@task(11, "Employee salary system (polymorphism)")
def task11():
    staff = [FullTimeEmployee("Asha Rao", 52000, bonus=4000), PartTimeEmployee("Ravi Kumar", 250, 95),
             ContractEmployee("Meena Iyer", 18000, 3), PartTimeEmployee("John D", 300, 40)]
    attempt("PayrollEmployee('x')", lambda: PayrollEmployee("x"))
    attempt("PartTimeEmployee('x', 100, 400)", lambda: PartTimeEmployee("x", 100, 400))
    attempt("ContractEmployee('x', 100, -1)", lambda: ContractEmployee("x", 100, -1))

    def show_payroll():
        print(f"\n{'Name':<14}{'Type':<10}{'Monthly salary':>16}")
        for person in staff:
            print(f"{person.name:<14}{person.kind:<10}{money(person.calculate_salary()):>16}")
        total = sum((p.calculate_salary() for p in staff), Decimal("0.00"))
        top = max(staff, key=lambda p: p.calculate_salary())
        print(f"{'Total payroll':<24}{money(total):>16}\nHighest paid: {top.name}")

    show_payroll()
    print("\nThe loop never checks the type: each object supplies its own calculate_salary().")
    print("Add an employee: 'full NAME SALARY [BONUS]', 'part NAME RATE HOURS' or 'contract NAME FEE PROJECTS' (blank to stop):")
    while True:
        parts = input("employee> ").strip().split()
        if not parts:
            break
        try:
            kind, rest = parts[0].lower(), parts[1:]
            if kind == "full" and len(rest) in (2, 3):
                staff.append(FullTimeEmployee(rest[0], *rest[1:]))
            elif kind == "part" and len(rest) == 3:
                staff.append(PartTimeEmployee(*rest))
            elif kind == "contract" and len(rest) == 3:
                staff.append(ContractEmployee(rest[0], rest[1], int(rest[2])))
            else:
                raise ValueError("use: full NAME SALARY [BONUS] | part NAME RATE HOURS | contract NAME FEE PROJECTS")
            show_payroll()
        except (ValueError, TypeError) as err:
            print("  Error:", err)


# ======================================================================
#  TASK 12 - EXPENSE TRACKER (mini project)
# ======================================================================
class Category:
    """A named spending category with an optional monthly budget."""

    def __init__(self, name, budget=None):
        self.name = clean_name(name, "Category name", 30)
        self.budget = None if budget is None else to_money(budget, name="Budget")

    def to_dict(self):
        return {"name": self.name, "budget": None if self.budget is None else str(self.budget)}

    def __repr__(self):
        return f"Category({self.name!r})"


class Expense:
    """One recorded expense. It validates its own data and knows nothing about collections."""

    def __init__(self, expense_id, amount, category, description="", when=None):
        if not isinstance(category, Category):
            raise TypeError("An expense needs a Category object")
        self.expense_id = expense_id
        self.amount = to_money(amount, name="Expense amount")
        self.category = category
        self.description = clean_name(description, "Description", 80) if description else "-"
        self.when = when or date.today()
        if not isinstance(self.when, date):
            raise TypeError("Date must be a date object")

    def to_dict(self):
        return {"id": self.expense_id, "amount": str(self.amount), "category": self.category.name,
                "description": self.description, "date": self.when.isoformat()}


class ExpenseManager:
    """Owns the categories and expenses and answers questions about them."""

    def __init__(self):
        self._categories = {}
        self._expenses = []
        self._ids = count(1)

    def add_category(self, name, budget=None):
        key = clean_name(name, "Category name", 30).lower()
        if key not in self._categories:
            self._categories[key] = Category(name, budget)
        elif budget is not None:
            self._categories[key].budget = to_money(budget, name="Budget")
        return self._categories[key]

    def add_expense(self, amount, category_name, description="", when=None):
        amount = to_money(amount, name="Expense amount")      # validate first, so a bad call changes nothing
        key = clean_name(category_name, "Category name", 30).lower()
        category = self._categories.get(key) or Category(category_name)
        expense = Expense(0, amount, category, description, when)
        expense.expense_id = next(self._ids)                 # only successful expenses use up an ID
        self._categories[key] = category                     # the category is created the first time it is used
        self._expenses.append(expense)
        return expense

    def list_expenses(self):
        return sorted(self._expenses, key=lambda e: (e.when, e.expense_id))

    def filter_by_category(self, name):
        key = name.strip().lower()
        if key not in self._categories:
            raise KeyError(f"No category named '{name}'")
        return [e for e in self.list_expenses() if e.category.name.lower() == key]

    def total(self, category_name=None):
        expenses = self._expenses if category_name is None else self.filter_by_category(category_name)
        return sum((e.amount for e in expenses), Decimal("0.00"))

    def totals_by_category(self):
        totals = {c.name: Decimal("0.00") for c in self._categories.values()}
        for expense in self._expenses:
            totals[expense.category.name] += expense.amount
        return totals

    @staticmethod
    def format_expenses(expenses):
        if not expenses:
            return "(no expenses)"
        lines = [f"{'ID':>3}  {'Date':<11}{'Category':<12}{'Amount':>10}  Description"]
        lines += [f"{e.expense_id:>3}  {e.when.isoformat():<11}{e.category.name:<12}{money(e.amount):>10}  {e.description}" for e in expenses]
        return "\n".join(lines)

    def summary(self):
        grand_total = self.total()
        if not self._expenses:
            return "No expenses recorded yet."
        lines = [f"{'Category':<12}{'Count':>6}{'Total':>12}{'Share':>8}  Budget"]
        for category in sorted(self._categories.values(), key=lambda c: c.name.lower()):
            spent = self.totals_by_category()[category.name]
            number = sum(1 for e in self._expenses if e.category is category)
            share = f"{spent / grand_total:.0%}" if grand_total else "0%"
            if category.budget is None:
                budget = "-"
            else:
                budget = f"{money(category.budget)} ({'OVER by ' + money(spent - category.budget) if spent > category.budget else 'ok'})"
            lines.append(f"{category.name:<12}{number:>6}{money(spent):>12}{share:>8}  {budget}")
        lines.append(f"{'All':<12}{len(self._expenses):>6}{money(grand_total):>12}")
        return "\n".join(lines)


@task(12, "Expense tracker (mini project)")
def task12():
    manager = ExpenseManager()
    manager.add_category("Food", 3000)
    manager.add_category("Travel", 2000)
    for amount, category, description, when in (
            ("450.50", "Food", "Groceries", date(2026, 12, 2)), ("120", "Travel", "Metro card", date(2026, 12, 3)),
            ("2800", "Food", "Restaurant dinner", date(2026, 12, 10)), ("1500", "Rent share", "Utilities", date(2026, 12, 12)),
            ("999.99", "Travel", "Train ticket", date(2026, 12, 15)), ("350", "Food", "Coffee and snacks", date(2026, 12, 18))):
        manager.add_expense(amount, category, description, when)
    print("All expenses:\n" + manager.format_expenses(manager.list_expenses()))
    print("\nFood only:\n" + manager.format_expenses(manager.filter_by_category("food")))
    print(f"\nTotal: {money(manager.total())} | Food total: {money(manager.total('Food'))}")
    print("\nSummary:\n" + manager.summary())
    print("\nChecks:")
    attempt("add_expense(-5, 'Food')", lambda: manager.add_expense(-5, "Food"))
    attempt("add_expense('abc', 'Food')", lambda: manager.add_expense("abc", "Food"))
    attempt("add_expense(10, '')", lambda: manager.add_expense(10, ""))
    attempt("filter_by_category('Gym')", lambda: manager.filter_by_category("Gym"))
    print("Expense.to_dict() is ready for JSON persistence later:", manager.list_expenses()[0].to_dict())
    print("\nYour turn: a = add, l = list, f = filter, t = totals, s = summary, q = quit")
    while True:
        choice = input("expenses> ").strip().lower()
        try:
            if choice in ("q", ""):
                break
            if choice == "a":
                amount, category = input("  Amount: "), input("  Category: ")
                description = input("  Description (optional): ")
                text = input("  Date YYYY-MM-DD (Enter = today): ").strip()
                when = datetime.strptime(text, "%Y-%m-%d").date() if text else None
                print("  Added expense", manager.add_expense(amount, category, description, when).expense_id)
            elif choice == "l":
                print(manager.format_expenses(manager.list_expenses()))
            elif choice == "f":
                print(manager.format_expenses(manager.filter_by_category(input("  Category: "))))
            elif choice == "t":
                for name, total in manager.totals_by_category().items():
                    print(f"  {name:<12}{money(total):>12}")
                print(f"  {'All':<12}{money(manager.total()):>12}")
            elif choice == "s":
                print(manager.summary())
            else:
                print("  Choose a, l, f, t, s or q.")
        except (ValueError, TypeError, KeyError) as err:
            print("  Error:", err.args[0] if err.args else err)


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 56)
    print("           Object-Oriented Programming Projects")
    print("=" * 56)
    for number, (title, _) in TASKS.items():
        print(f"  {number:>2}. {title}")


def main():
    show_menu()
    while True:
        choice = input("\nTask number (m = menu, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            break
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


if __name__ == "__main__":
    main()