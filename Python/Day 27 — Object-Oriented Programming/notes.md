# Day 27 — Object-Oriented Programming (OOP)

## 1. Introduction

Object-Oriented Programming (OOP) organizes programs around **objects**. An object combines data (attributes) and behavior (methods). Python supports procedural, functional, and object-oriented programming; OOP is useful when modeling entities with state and behavior, such as students, bank accounts, products, employees, and orders.

For example, a student may have:
- Data: name, roll number, marks.
- Behavior: calculate average, display details, update marks.

```python
class Student:
    def display(self):
        print("Student details")


student = Student()
student.display()
```

This chapter covers classes, objects, attributes, methods, constructors, encapsulation, inheritance, polymorphism, composition, special methods, and abstract base classes.

---

# Part A — Classes and Objects

## 2. What Is a Class?

A **class** is a blueprint or definition used to create objects. It describes the attributes and methods that its instances can have.

```python
class ClassName:
    pass
```

Example:

```python
class Car:
    def start(self):
        print("Car started")
```

- `class` defines a class.
- `Car` is the class name.
- `start()` is an instance method.
- `self` refers to the instance on which the method is called.
- `pass` is a placeholder statement.

Class names normally use **PascalCase**, such as `StudentRecord`, `BankAccount`, and `ShoppingCart`.

## 3. What Is an Object?

An **object** is an instance of a class. Create one by calling the class:

```python
class Car:
    def start(self):
        print("Car started")


car1 = Car()
car2 = Car()

car1.start()
car2.start()
```

`car1` and `car2` are separate instances of the same class. Each object can maintain its own state.

```python
class Car:
    pass


car1 = Car()
car2 = Car()

car1.color = "Red"
car2.color = "Blue"

print(car1.color)
print(car2.color)
```

This example adds attributes dynamically. In most application code, initialize instance attributes in the constructor so objects have a predictable structure.

## 4. Attributes and Methods

**Attributes** are variables associated with a class or object. They store data.

**Methods** are functions defined inside a class. They describe behavior associated with the class or its objects.

```python
class Student:
    def set_name(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


student = Student()
student.set_name("Aarav")
student.display()
```

`self.name` stores data on the current object; `name` is a parameter local to the method.

---

# Part B — Constructors and Initialization

## 5. The `__init__()` Method

`__init__()` is an initializer method automatically called after a new instance has been created. It is commonly used to initialize instance attributes.

```python
class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number

    def display(self):
        print("Name:", self.name)
        print("Roll number:", self.roll_number)


student1 = Student("Aarav", 101)
student2 = Student("Meera", 102)

student1.display()
student2.display()
```

### Understanding `self`

`self` is a conventional name for the first parameter of an instance method. It refers to the instance on which the method is called.

```python
student1.display()
```

Python effectively passes `student1` as the first argument to the bound method. `self` is not a reserved keyword, but using it is the established convention.

### Default arguments

```python
class Product:
    def __init__(self, name, price=0):
        self.name = name
        self.price = price


p1 = Product("Notebook")
p2 = Product("Pen", 15)
```

### Constructor validation

```python
class Product:
    def __init__(self, name, price):
        if not name.strip():
            raise ValueError("Product name cannot be empty")
        if price < 0:
            raise ValueError("Price cannot be negative")

        self.name = name
        self.price = price
```

A constructor should establish a valid initial state.

## 6. The `__new__()` Method

Python object creation has two important stages:

1. `__new__()` creates and returns a new instance.
2. `__init__()` initializes that instance.

`__new__()` is a class-level creation method. It is less commonly overridden than `__init__()`.

```python
class Example:
    def __new__(cls):
        print("Creating object")
        instance = super().__new__(cls)
        return instance

    def __init__(self):
        print("Initializing object")


obj = Example()
```

Use `__new__()` when controlling instance creation is necessary, such as for certain immutable types or specialized object-construction patterns. For ordinary classes, implement `__init__()`.

---

# Part C — Instance, Class, and Static Methods

## 7. Instance Methods

An instance method operates on a particular object. Its first parameter is conventionally `self`.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase_salary(self, amount):
        self.salary += amount

    def display(self):
        print(self.name, self.salary)


employee = Employee("Riya", 30000)
employee.increase_salary(5000)
employee.display()
```

Instance methods are suitable when behavior depends on or changes an individual object's state.

## 8. Class Attributes

A class attribute is defined in the class body and is shared through the class unless an instance shadows it.

```python
class Employee:
    company = "ABC Technologies"

    def __init__(self, name):
        self.name = name


e1 = Employee("Aarav")
e2 = Employee("Meera")

print(e1.company)
print(e2.company)
print(Employee.company)
```

Changing the class attribute:

```python
Employee.company = "XYZ Technologies"
```

Instances that have not shadowed `company` observe the updated class attribute.

### Instance attribute versus class attribute

```python
class Student:
    school = "Central School"

    def __init__(self, name):
        self.name = name


s1 = Student("Aarav")
s2 = Student("Meera")

s1.school = "Different School"

print(s1.school)       # Instance attribute
print(s2.school)       # Class attribute
print(Student.school)  # Class attribute
```

Assigning `s1.school` creates an instance attribute that shadows the class attribute for `s1`; it does not modify `Student.school`.

### Mutable class attributes

A mutable class attribute is shared by instances that access it through the class.

```python
class Team:
    members = []

    def add_member(self, name):
        self.members.append(name)


team1 = Team()
team2 = Team()

team1.add_member("Aarav")
print(team2.members)
```

Both objects access the same list. If each object needs its own list, initialize it in `__init__()`:

```python
class Team:
    def __init__(self):
        self.members = []
```

## 9. Class Methods

A class method receives the class as its first argument, conventionally named `cls`. Use `@classmethod`.

```python
class Employee:
    company = "ABC Technologies"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_company(cls, company_name):
        cls.company = company_name


Employee.change_company("XYZ Technologies")
print(Employee.company)
```

### Alternative constructors

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split(",")
        return cls(name.strip(), int(age))


student = Student.from_string("Aarav, 21")
```

Using `cls(...)` rather than hardcoding the class name helps the alternative constructor work with subclasses.

## 10. Static Methods

A static method does not automatically receive `self` or `cls`. Use `@staticmethod`.

```python
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b


print(Calculator.add(10, 20))
```

A static method is useful when a function logically belongs to a class but does not need instance or class state.

## 11. Comparing Method Types

| Feature | Instance method | Class method | Static method |
|---|---|---|---|
| Decorator | None | `@classmethod` | `@staticmethod` |
| First parameter | `self` | `cls` | No automatic first parameter |
| Instance state | Available | Not directly through an instance parameter | Not automatic |
| Common purpose | Object behavior | Class behavior and alternative constructors | Related utility behavior |

---

# Part D — Encapsulation and Properties

## 12. What Is Encapsulation?

Encapsulation means organizing data and operations that work on that data within a class, while controlling how the object's state is accessed or changed.

A bank account should not allow arbitrary invalid balance changes:

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
```

The methods enforce rules instead of allowing every caller to implement balance updates independently.

## 13. Attribute Naming Conventions

Python does not enforce private access in the same way as some languages. It uses naming conventions and name mangling.

### Public attributes

A normal attribute is public by convention:

```python
self.name = "Aarav"
```

### Protected-style attributes

A single leading underscore indicates that an attribute is intended for internal or subclass use by convention:

```python
self._balance = 5000
```

This is a convention, not an access restriction. Code can still access `_balance`.

### Name-mangled attributes

A double leading underscore (without a double trailing underscore) triggers name mangling:

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
```

Python transforms the attribute name to include the class name, approximately `_BankAccount__balance`. This helps avoid accidental name clashes in subclasses. It does not provide strong security or make data inaccessible.

Use double underscores when name mangling solves a real naming-conflict problem, not as a default for every attribute.

## 14. Getter and Setter Methods

A getter retrieves an attribute value. A setter changes it after applying validation.

```python
class Student:
    def __init__(self, age):
        self.set_age(age)

    def get_age(self):
        return self._age

    def set_age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value


student = Student(21)
print(student.get_age())
student.set_age(22)
```

Python properties provide a more natural attribute-style interface.

## 15. The `@property` Decorator

A property allows a method to be accessed like an attribute.

```python
class Student:
    def __init__(self, age):
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value


student = Student(21)
print(student.age)
student.age = 22
```

Although the caller uses attribute syntax, the getter and setter methods run.

### Read-only and computed properties

```python
class Circle:
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self._radius = radius

    @property
    def area(self):
        return 3.14159 * self._radius ** 2


circle = Circle(5)
print(circle.area)
```

A property with a getter but no setter cannot normally be assigned through that property. Computed properties calculate values from other attributes and avoid storing a potentially inconsistent duplicate value.

---

# Part E — Inheritance

## 16. What Is Inheritance?

Inheritance allows a class to derive behavior and attributes from another class.

The existing class is the **parent**, **base**, or **superclass**. The derived class is the **child**, **derived**, or **subclass**.

```python
class Parent:
    pass


class Child(Parent):
    pass
```

Example:

```python
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


dog = Dog()
dog.eat()
dog.bark()
```

The `Dog` class inherits `eat()` from `Animal`.

## 17. Extending a Parent Class

A child class can add its own attributes and methods. When the parent already initializes inherited state, use `super()` rather than duplicating that initialization.

## 18. The `super()` Function

`super()` provides a proxy for accessing methods in the next class in the method resolution order (MRO).

```python
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}")


class Student(Person):
    def __init__(self, name, roll_number):
        super().__init__(name)
        self.roll_number = roll_number

    def display(self):
        self.introduce()
        print("Roll number:", self.roll_number)


student = Student("Aarav", 101)
student.display()
```

Benefits:
- Avoids repeating parent initialization code.
- Supports cooperative multiple inheritance when classes are designed consistently.
- Makes code easier to maintain when parent behavior changes.

Do not assume `super()` always means “call my direct parent.” It follows the class's MRO.

## 19. Method Overriding

A child class can provide its own implementation of an inherited method. This is method overriding.

```python
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


Dog().sound()
Cat().sound()
```

A subclass can also extend parent behavior:

```python
class Employee:
    def display(self):
        print("Employee details")


class Manager(Employee):
    def display(self):
        super().display()
        print("Manager responsibilities")
```

## 20. Types of Inheritance

### Single inheritance

One child inherits from one parent.

```python
class Animal:
    pass

class Dog(Animal):
    pass
```

### Multilevel inheritance

A class inherits from a class that already inherits from another class.

```python
class LivingThing:
    pass

class Animal(LivingThing):
    pass

class Dog(Animal):
    pass
```

### Hierarchical inheritance

Multiple child classes inherit from the same parent.

```python
class Animal:
    pass

class Dog(Animal):
    pass

class Cat(Animal):
    pass
```

### Multiple inheritance

A class inherits from more than one parent.

```python
class Flyer:
    def fly(self):
        print("Flying")


class Swimmer:
    def swim(self):
        print("Swimming")


class Duck(Flyer, Swimmer):
    pass


duck = Duck()
duck.fly()
duck.swim()
```

Multiple inheritance can combine independent behaviors, but it should be designed carefully because method resolution can become complex.

### Hybrid inheritance

Hybrid inheritance combines multiple inheritance structures. It can introduce complex method resolution and should be used only when the design benefits from it.

## 21. Method Resolution Order (MRO)

When a class inherits from multiple classes, Python needs a defined order for looking up methods and attributes. This is the Method Resolution Order.

```python
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass


print(D.mro())
```

Python uses the C3 linearization algorithm to determine a consistent order.

Example with overlapping methods:

```python
class A:
    def show(self):
        print("A")


class B(A):
    def show(self):
        print("B")


class C(A):
    def show(self):
        print("C")


class D(B, C):
    pass


D().show()
print(D.mro())
```

Because of the MRO, `B.show()` is selected first for this class definition. `super()` follows this order, which is especially important in cooperative multiple inheritance.

---

# Part F — Polymorphism and Duck Typing

## 22. What Is Polymorphism?

Polymorphism means different objects can be used through a common interface while providing different behavior.

```python
class Circle:
    def area(self):
        return 3.14159 * 5 ** 2


class Rectangle:
    def area(self):
        return 10 * 5


shapes = [Circle(), Rectangle()]

for shape in shapes:
    print(shape.area())
```

The same operation, `area()`, works with different object types.

## 23. Duck Typing

Python commonly uses **duck typing**: code focuses on whether an object supports the required behavior rather than checking its exact class.

```python
class PDFDocument:
    def open(self):
        print("Opening PDF")


class WordDocument:
    def open(self):
        print("Opening Word document")


def open_document(document):
    document.open()


open_document(PDFDocument())
open_document(WordDocument())
```

`open_document()` only needs an object with a compatible `open()` method. Duck typing supports flexible code, but the required interface should be clear and documented.

## 24. Polymorphism Through Inheritance

```python
class Notification:
    def send(self):
        raise NotImplementedError


class EmailNotification(Notification):
    def send(self):
        print("Sending email")


class SMSNotification(Notification):
    def send(self):
        print("Sending SMS")


def send_notification(notification):
    notification.send()


for notification in [EmailNotification(), SMSNotification()]:
    send_notification(notification)
```

Each subclass provides a different implementation of the same operation. For formal interface enforcement, abstract base classes can be used.

---

# Part G — Composition and Aggregation

## 25. What Is Composition?

Composition models a **has-a** relationship. An object contains or owns other objects that form part of its structure or behavior.

```python
class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()
        print("Car is ready")


car = Car()
car.start()
```

The `Car` creates and owns its `Engine` in this example.

## 26. What Is Aggregation?

Aggregation is also a has-a relationship, but the contained object can exist independently of the container.

```python
class Employee:
    def __init__(self, name):
        self.name = name


class Department:
    def __init__(self, name, employees=None):
        self.name = name
        self.employees = employees if employees is not None else []

    def add_employee(self, employee):
        self.employees.append(employee)


employee1 = Employee("Aarav")
employee2 = Employee("Meera")

department = Department("Development", [employee1, employee2])
```

The employees are created independently and then passed to the department.

| Feature | Composition | Aggregation |
|---|---|---|
| Relationship | Strong has-a | Looser has-a |
| Ownership | Container typically owns component | Container references an independently existing object |
| Lifecycle | Often tied to container design | Can exist independently |
| Example | Car and internally owned engine | Department and employees |

These terms describe design relationships. Python does not enforce them through special keywords.

## 27. Composition versus Inheritance

Inheritance represents an **is-a** relationship:
- A dog is an animal.
- A manager is an employee.

Composition represents a **has-a** relationship:
- A car has an engine.
- A computer has a processor.

Prefer composition when an object needs to use another object's functionality without becoming a specialized form of that object.

```python
class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self, engine):
        self.engine = engine

    def start(self):
        self.engine.start()


engine = Engine()
car = Car(engine)
car.start()
```

This also makes it easier to replace the engine with another compatible object.

---

# Part H — Special (Dunder) Methods

## 28. What Are Dunder Methods?

Dunder means **double underscore**. Dunder methods are special methods whose names begin and end with double underscores. They allow user-defined classes to work with Python operations and built-in functions.

Examples include `__init__`, `__str__`, `__repr__`, `__len__`, `__eq__`, `__add__`, `__iter__`, and `__contains__`.

Prefer the corresponding Python operation or built-in function rather than calling these methods directly in ordinary code.

## 29. `__str__()` and `__repr__()`

`__str__()` defines a readable string representation, generally intended for users.

```python
class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number

    def __str__(self):
        return f"{self.name} (Roll: {self.roll_number})"


student = Student("Aarav", 101)
print(student)
```

`__repr__()` defines a developer-oriented representation. Ideally, it is unambiguous and, when practical, looks like a valid expression that could recreate the object.

```python
class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number

    def __repr__(self):
        return (
            f"Student(name={self.name!r}, "
            f"roll_number={self.roll_number!r})"
        )


student = Student("Aarav", 101)
print(repr(student))
```

If `__str__()` is not defined, Python can fall back to `__repr__()` for string conversion.

## 30. `__len__()`

Defines behavior for the built-in `len()` function.

```python
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)


playlist = Playlist(["Song A", "Song B", "Song C"])
print(len(playlist))
```

The returned length should be a non-negative integer.

## 31. `__eq__()`

Defines equality behavior for `==`.

```python
class Student:
    def __init__(self, roll_number):
        self.roll_number = roll_number

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.roll_number == other.roll_number


s1 = Student(101)
s2 = Student(101)
print(s1 == s2)
```

Without custom equality, instances of a normal user-defined class generally compare by identity. Returning `NotImplemented` for unsupported types allows Python to try the other operand's comparison behavior or apply its normal fallback.

## 32. `__add__()`

Defines behavior for the `+` operator.

```python
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.amount + other.amount)

    def __repr__(self):
        return f"Money({self.amount})"


m1 = Money(100)
m2 = Money(200)
print(m1 + m2)
```

Operator overloading should behave intuitively for the class.

## 33. Other Useful Special Methods

| Method | Related operation | Purpose |
|---|---|---|
| `__init__()` | Object initialization | Initialize an instance |
| `__new__()` | Object creation | Create and return an instance |
| `__str__()` | `str(obj)` | User-friendly string |
| `__repr__()` | `repr(obj)` | Developer-oriented representation |
| `__len__()` | `len(obj)` | Define object length |
| `__bool__()` | `bool(obj)` | Define truth-value behavior |
| `__eq__()` | `obj1 == obj2` | Define equality |
| `__lt__()` | `obj1 < obj2` | Define less-than comparison |
| `__add__()` | `obj1 + obj2` | Define addition |
| `__sub__()` | `obj1 - obj2` | Define subtraction |
| `__mul__()` | `obj1 * obj2` | Define multiplication |
| `__getitem__()` | `obj[key]` | Define indexed/key access |
| `__setitem__()` | `obj[key] = value` | Define indexed/key assignment |
| `__contains__()` | `value in obj` | Define membership |
| `__iter__()` | `iter(obj)` | Return an iterator |
| `__next__()` | `next(obj)` | Return next iterator item |
| `__enter__()` | `with` statement | Enter a context manager |
| `__exit__()` | `with` statement | Exit a context manager |

Do not implement special methods without a clear need. Their behavior should follow Python's expectations for the associated operation.

---

# Part I — Abstract Classes and Interfaces

## 34. What Is an Abstract Class?

An abstract class defines a common structure or interface for subclasses. It can declare methods that subclasses are expected to implement.

Python provides the `abc` module for abstract base classes.

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
```

A class containing unimplemented abstract methods cannot normally be instantiated.

## 35. Implementing an Abstract Class

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


rectangle = Rectangle(10, 5)
print(rectangle.area())
```

If a subclass does not implement all inherited abstract methods, it remains abstract and cannot be instantiated.

## 36. Abstract Properties and Class Methods

Abstract methods can be combined with other method types.

Abstract property:

```python
from abc import ABC, abstractmethod


class Employee(ABC):
    @property
    @abstractmethod
    def salary(self):
        pass
```

A concrete subclass must implement the property.

Abstract class method:

```python
from abc import ABC, abstractmethod


class Serializer(ABC):
    @classmethod
    @abstractmethod
    def format_name(cls):
        pass
```

Decorator ordering matters for some combinations. Follow standard `abc` patterns when defining abstract properties and methods.

## 37. Why Use Abstract Base Classes?

They are useful when:
- Several classes must provide the same required operations.
- A common interface should be explicit.
- Instantiating an incomplete base class should be prevented.
- A larger program needs predictable behavior from different implementations.

Abstract base classes are not required for every polymorphic design. Python's duck typing often provides sufficient flexibility.

---

# Part J — Practical OOP Design

## 38. Example: Bank Account System

This combines constructors, instance methods, encapsulation, properties, and string representations.

```python
class BankAccount:
    bank_name = "National Bank"

    def __init__(self, account_holder, initial_balance=0):
        if not account_holder.strip():
            raise ValueError("Account holder name cannot be empty")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.account_holder = account_holder
        self._balance = initial_balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= amount

    def __str__(self):
        return f"{self.account_holder} | Balance: {self.balance:.2f}"


account = BankAccount("Aarav", 5000)
account.deposit(1500)
account.withdraw(1000)
print(account)
```

The `_balance` attribute is protected by convention, not by a security boundary. The methods provide the intended public interface for changing it.

## 39. Example: Employee Management System

This demonstrates inheritance and method overriding.

```python
class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def calculate_salary(self):
        raise NotImplementedError

    def display(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)


class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, monthly_salary):
        super().__init__(name, employee_id)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, hourly_rate, hours_worked):
        super().__init__(name, employee_id)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


employees = [
    FullTimeEmployee("Aarav", 101, 40000),
    PartTimeEmployee("Meera", 102, 500, 60)
]

for employee in employees:
    employee.display()
    print("Salary:", employee.calculate_salary())
    print()
```

For a stricter design, make `Employee` an abstract base class and mark `calculate_salary()` as abstract.

## 40. Example: Shopping Cart Using Composition

```python
class Product:
    def __init__(self, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        self.products.remove(product)

    def total(self):
        return sum(product.price for product in self.products)


cart = ShoppingCart()
cart.add_product(Product("Keyboard", 1200))
cart.add_product(Product("Mouse", 600))
cart.add_product(Product("USB Drive", 450))

print("Total:", cart.total())
```

The cart collaborates with product objects rather than inheriting from `Product`.

---

# Part K — Common OOP Mistakes and Best Practices

## 41. Common Mistakes

1. **Forgetting `self`:** Instance methods need an instance parameter as their first parameter.
2. **Confusing local variables and attributes:** `name` and `self.name` are not the same.
3. **Using mutable class attributes unintentionally:** A shared list or dictionary can cause state to leak between instances.
4. **Repeating parent initialization:** Use `super().__init__()` when appropriate.
5. **Using inheritance for every relationship:** A has-a relationship often suggests composition.
6. **Overusing private-style names:** A single underscore is usually enough to communicate internal use.
7. **Exposing invalid state:** Use methods, validation, and properties when an attribute has constraints.
8. **Writing very large classes:** Separate unrelated responsibilities into smaller classes.
9. **Creating unnecessary classes:** A simple function or data structure may be enough for a small task.
10. **Confusing class and instance attributes:** Assigning through an instance can shadow a class attribute.
11. **Ignoring MRO in multiple inheritance:** Understand method lookup and cooperative `super()` calls.
12. **Using `is` for value equality:** Use `==` to compare values; `is` checks object identity.
13. **Implementing special methods inconsistently:** Follow expected behavior for the associated operation.
14. **Assuming name mangling provides security:** It is a naming mechanism, not access control.
15. **Using abstract classes without a clear interface need:** Do not add abstraction merely to make a design look complex.

## 42. OOP Best Practices

- Give each class a clear responsibility.
- Use descriptive class, attribute, and method names.
- Keep objects in a valid state.
- Prefer instance attributes for per-object data.
- Use class attributes only for genuinely shared class-level data.
- Use properties when controlled attribute access improves the interface.
- Use inheritance for meaningful is-a relationships.
- Prefer composition when objects collaborate or contain other objects.
- Keep methods focused and reasonably small.
- Use `super()` for cooperative inheritance.
- Document public behavior and important assumptions.
- Test classes through their public interfaces.
- Avoid unnecessary getters and setters when direct attributes are sufficient.
- Follow the principle of least surprise: methods should behave as their names suggest.

---

# Part L — OOP Quick Reference

## 43. Core Syntax

| Concept | Syntax |
|---|---|
| Define a class | `class Student:` |
| Create an object | `student = Student()` |
| Initialize instance | `def __init__(self):` |
| Instance method | `def display(self):` |
| Class attribute | `school = "ABC"` in class body |
| Class method | `@classmethod` |
| Static method | `@staticmethod` |
| Inheritance | `class Child(Parent):` |
| Call next implementation in MRO | `super().method()` |
| Property getter | `@property` |
| Property setter | `@name.setter` |
| Abstract base class | `class Shape(ABC):` |
| Abstract method | `@abstractmethod` |

## 44. Method Type Reference

| Method type | First parameter | Typical use |
|---|---|---|
| Instance method | `self` | Work with object state |
| Class method | `cls` | Work with class state or create instances |
| Static method | None automatically | Related utility operation |

## 45. Relationship Reference

| Relationship | Meaning | Example |
|---|---|---|
| Is-a | Inheritance | Dog is an Animal |
| Has-a (composition) | One object owns/components another | Car has an Engine |
| Has-a (aggregation) | One object references an independently existing object | Department has Employees |
| Polymorphism | Common operation, different implementations | Different shapes implement `area()` |
| Duck typing | Compatibility based on supported behavior | Different objects implement `open()` |

---

# Part M — Practical Tasks

Complete these tasks in your `practice.py` file. Use separate classes for separate responsibilities. Do not put every operation into one large class.

## Task 1: Student Class

Create a `Student` class with:
- Name.
- Roll number.
- Marks in multiple subjects.
- A method to calculate total marks.
- A method to calculate average marks.
- A method to display student details.

Validate marks so that they fall within an appropriate range.

## Task 2: Bank Account

Create a `BankAccount` class with:
- Account holder.
- Account number.
- Balance.
- Deposit method.
- Withdrawal method.
- Balance property.
- Transaction validation.

Prevent negative deposits and withdrawals and reject withdrawals that exceed the available balance.

## Task 3: Employee and Manager

Create a parent `Employee` class and a child `Manager` class. The parent should store common employee information. The manager should add department information and override a method to display manager-specific details. Use `super()`.

## Task 4: Class and Static Methods

Create a `Temperature` class that stores a temperature in Celsius. Implement:
- An instance method to convert the stored value to Fahrenheit.
- A class method to create an object from a Fahrenheit value.
- A static method to check whether a numeric temperature is above absolute zero in Celsius.

## Task 5: Product Inventory

Create a `Product` class and an `Inventory` class. Support adding products, updating stock, removing products, searching by name, and calculating total inventory value. Use composition.

## Task 6: Shape Polymorphism

Create `Circle`, `Rectangle`, and `Triangle` classes. Each should implement `area()`. Store objects in one list and calculate their areas through a common loop.

## Task 7: Library Management

Create classes for `Book`, `Member`, and `Library`. Support adding books, registering members, borrowing books, and returning books. Prevent borrowing an unavailable book and returning a book that is not currently borrowed. Decide which objects should own or reference other objects.

## Task 8: Abstract Payment System

Create an abstract `Payment` class with an abstract `pay()` method. Implement `CashPayment`, `CardPayment`, and `UPIPayment`. Use a common function to process different payment objects. Do not store real card numbers, PINs, or payment credentials in this practice program.

## Task 9: Operator Overloading

Create a `Vector` class with two-dimensional coordinates, `__repr__()` for a useful representation, `__add__()` for vector addition, and `__eq__()` for equality comparison. Test compatible and incompatible types.

## Task 10: Shopping Cart

Create `Product`, `CartItem`, and `ShoppingCart` classes. Support adding items, removing items, updating quantities, and calculating the total. Use composition and validate quantities.

## Task 11: Employee Salary System

Create an abstract `Employee` class with `calculate_salary()`. Implement full-time, part-time, and contract employee classes. Store employees in a collection and calculate each salary through polymorphism.

## Task 12: Mini OOP Project — Expense Tracker

Build a small expense tracker using `Category`, `Expense`, and `ExpenseManager` classes. Support adding expenses, listing expenses, filtering by category, calculating totals, and displaying a summary. Keep each class responsible for a clear part of the system. Persistence can be added later using JSON or CSV.

---

# Part N — Independent Practice Questions

Try these independently. Write code for programming tasks and use small experiments to understand behavior.

## A. Classes and Objects

1. What is a class?
2. What is an object?
3. Create a `Car` class with a `start()` method.
4. Create two objects of the same class and give them different attributes.
5. Explain the difference between an attribute and a method.
6. Why is `self` used in instance methods?
7. What happens when a class is called?
8. Can an object have attributes that were not defined in the class body?
9. Explain why initializing attributes in `__init__()` is generally preferable.
10. Create a class representing a book with title, author, and price.

## B. Constructors and Methods

11. What is the purpose of `__init__()`?
12. What is the difference between `__new__()` and `__init__()`?
13. Create a class with default constructor arguments.
14. Create a constructor that validates its input.
15. Explain the difference between a local variable and an instance attribute.
16. Create a class with an instance method that modifies object state.
17. Create a class with a class attribute and two instances.
18. Demonstrate how an instance attribute can shadow a class attribute.
19. Explain why mutable class attributes can cause unexpected shared state.
20. Create a class method that changes a class-level setting.
21. Create an alternative constructor using `@classmethod`.
22. Create a static method that validates a value.
23. Explain the difference between instance, class, and static methods.

## C. Encapsulation and Properties

24. What is encapsulation?
25. What is the meaning of a single leading underscore?
26. What is name mangling?
27. Does a double underscore make an attribute secure or inaccessible?
28. Create getter and setter methods for an age attribute.
29. Rewrite the getter and setter using `@property`.
30. Create a read-only property for the area of a circle.
31. Explain the difference between a stored attribute and a computed property.
32. Why should an object protect important invariants?

## D. Inheritance and Polymorphism

33. What is inheritance?
34. Explain parent and child classes.
35. Create a single-inheritance example.
36. Create a multilevel-inheritance example.
37. Create a hierarchical-inheritance example.
38. Create a multiple-inheritance example.
39. What is method overriding?
40. How does `super()` work?
41. Why is `super()` useful in constructors?
42. What is the Method Resolution Order?
43. Use `ClassName.mro()` to inspect an inheritance hierarchy.
44. What is polymorphism?
45. Explain duck typing with an example.
46. Create two classes with the same method name but different behavior.
47. Write one function that works with multiple compatible object types.
48. What is the difference between overriding and overloading in Python? Consider that Python does not provide traditional signature-based method overloading in the same way as some languages.

## E. Composition, Special Methods, and Abstraction

49. What is composition?
50. What is aggregation?
51. Explain the difference between composition and inheritance.
52. Create a `Car` class that contains an `Engine` object.
53. Create a `Department` class that references independently created employee objects.
54. What are dunder methods?
55. What is the difference between `__str__()` and `__repr__()`?
56. Implement `__len__()` for a custom collection.
57. Implement `__eq__()` for a class representing a product.
58. Implement `__add__()` for a vector class.
59. What is an abstract base class?
60. What does `@abstractmethod` do?
61. Why can an abstract class not normally be instantiated while required abstract methods remain unimplemented?
62. Create an abstract `Shape` class and concrete shape subclasses.

## F. Integrated OOP Practice

63. Design a library management system using classes.
64. Design a product inventory using composition.
65. Design a payment system using an abstract base class.
66. Design an employee salary system using inheritance and polymorphism.
67. Design an expense tracker with separate classes for expenses and expense management.
68. Explain how you would decide whether a relationship should use inheritance or composition.
69. Identify responsibilities that should be kept outside a class.
70. Write tests for a class that validates and updates a bank account balance.

---

# Part O — Interview and Revision Questions

## OOP Fundamentals

1. What is Object-Oriented Programming?
2. What are the main concepts commonly associated with OOP?
3. What is a class?
4. What is an object?
5. What is the difference between a class and an object?
6. What are attributes and methods?
7. What is the purpose of `self`?
8. Is `self` a Python keyword?
9. What happens when an object is created?
10. What is the purpose of `__init__()`?
11. What is the difference between `__new__()` and `__init__()`?
12. Can a class have multiple instances?
13. What is the difference between instance and class attributes?
14. What happens if an instance assigns a value to an attribute that also exists on its class?
15. Why should mutable class attributes be used carefully?

## Methods and Encapsulation

16. What are instance methods?
17. What are class methods?
18. What are static methods?
19. What is the difference between `self` and `cls`?
20. What is an alternative constructor?
21. What is encapsulation?
22. How does Python indicate that an attribute is intended for internal use?
23. What is name mangling?
24. Does Python have strict private attributes?
25. What is a property?
26. What are the benefits of `@property`?
27. What is the difference between a property and a normal method?
28. How can a read-only property be created?
29. Why is input validation important in object initialization?

## Inheritance and Polymorphism

30. What is inheritance?
31. What are the advantages of inheritance?
32. What is single inheritance?
33. What is multiple inheritance?
34. What is multilevel inheritance?
35. What is hierarchical inheritance?
36. What is method overriding?
37. What is the purpose of `super()`?
38. Does `super()` always call the direct parent class?
39. What is the Method Resolution Order?
40. What is polymorphism?
41. What is duck typing?
42. How does polymorphism reduce conditional code?
43. What is the difference between an is-a and a has-a relationship?
44. When should composition be preferred over inheritance?

## Special Methods and Abstraction

45. What are special or dunder methods?
46. What is the purpose of `__str__()`?
47. What is the purpose of `__repr__()`?
48. What is the difference between `__str__()` and `__repr__()`?
49. What is operator overloading?
50. How does `__add__()` support the `+` operator?
51. What is the purpose of `__eq__()`?
52. What is an abstract base class?
53. What does the `abc` module provide?
54. What does `@abstractmethod` enforce?
55. Can an abstract class contain implemented methods?
56. What is the difference between an abstract base class and duck typing?

## Design and Practical Questions

57. How would you design a bank account class?
58. How would you model a library with books and members?
59. How would you model different employee salary types?
60. How would you decide whether to use inheritance or composition?
61. What makes a class maintainable?
62. Why should a class have a clear responsibility?
63. What are common signs that a class is doing too much?
64. How can you test a class without testing its internal implementation?
65. What is meant by keeping an object in a valid state?
66. How can properties help maintain object invariants?
67. How can polymorphism make a payment-processing design extensible?
68. Why should special methods follow expected Python behavior?
69. What problems can arise from complex multiple inheritance?
70. How would you refactor a large procedural program into classes without creating unnecessary abstractions?

---

# 46. Quick Summary

- A **class** defines a type of object; an **object** is an instance of that class.
- Attributes represent data, while methods represent behavior.
- `self` refers to the current instance in an instance method.
- `__init__()` initializes a newly created object; `__new__()` creates and returns it.
- Instance methods work with object state, class methods receive `cls`, and static methods receive no automatic first argument.
- Class attributes are shared through the class unless shadowed by instance attributes.
- Encapsulation organizes state and behavior and provides controlled operations for maintaining valid state.
- Python uses naming conventions and name mangling rather than strict private access modifiers.
- `@property` provides controlled attribute-style access and supports computed or validated attributes.
- Inheritance lets a child class reuse and extend a parent class.
- `super()` follows the Method Resolution Order and supports cooperative inheritance.
- Polymorphism allows different objects to provide a common operation with different behavior.
- Duck typing focuses on supported behavior rather than exact class identity.
- Composition and aggregation represent has-a relationships; inheritance represents an is-a relationship.
- Dunder methods integrate custom objects with built-in Python operations.
- Abstract base classes define interfaces and can require subclasses to implement specific methods.
- Good OOP design favors clear responsibilities, valid object state, simple interfaces, and composition where appropriate.

