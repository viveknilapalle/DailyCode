
"""
Day 03: Operators and Expressions
Topic: Python Operators

Instructions:
1. Read each problem carefully.
2. Write your solution below the respective question.
3. Do not use eval() for calculations.
4. Test your code with different inputs.
"""

# ============================================================
# SECTION 1: ARITHMETIC OPERATORS
# ============================================================

# Q1. Take two numbers as input and display their:
#     Sum, Difference, Product, Division, Floor division,
#     Modulus, Exponentiation

print("\n--- Q1: Arithmetic Operations ---")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Floor Division:", a // b)
    print("Modulus:", a % b)
else:
    print("Division by zero is not allowed.")

print("Exponentiation:", a ** b)


# Q2. Convert seconds into minutes and remaining seconds.

print("\n--- Q2: Seconds to Minutes ---")

seconds = int(input("Enter total seconds: "))

minutes = seconds // 60
remaining_seconds = seconds % 60

print("Minutes:", minutes)
print("Remaining seconds:", remaining_seconds)


# Q3. Calculate square and cube of a number.

print("\n--- Q3: Square and Cube ---")

number = float(input("Enter a number: "))

print("Square:", number ** 2)
print("Cube:", number ** 3)


# Q4. Swap two integers using arithmetic operators only.

print("\n--- Q4: Swap Two Numbers ---")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a + b
b = a - b
a = a - b

print("After swapping:")
print("First number:", a)
print("Second number:", b)


# Q5. Calculate bill after applying discount.

print("\n--- Q5: Discount Calculator ---")

price = float(input("Enter original price: "))
discount = float(input("Enter discount percentage: "))

discount_amount = price * discount / 100
final_price = price - discount_amount

print("Discount amount:", discount_amount)
print("Final bill amount:", final_price)


# ============================================================
# SECTION 2: COMPARISON OPERATORS
# ============================================================

# Q6. Compare two numbers.

print("\n--- Q6: Comparison Operators ---")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("First is greater:", a > b)
print("First is smaller:", a < b)
print("Both are equal:", a == b)
print("Both are not equal:", a != b)


# Q7. Check student's marks.

print("\n--- Q7: Marks Comparison ---")

marks = float(input("Enter student's marks: "))

print("Marks >= 40:", marks >= 40)
print("Marks < 40:", marks < 40)
print("Marks == 100:", marks == 100)


# Q8. Check whether age is between 18 and 60.

print("\n--- Q8: Age Eligibility ---")

age = int(input("Enter your age: "))

print("Age between 18 and 60:", age >= 18 and age <= 60)


# ============================================================
# SECTION 3: LOGICAL OPERATORS
# ============================================================

# Q9. Voting eligibility based on age and nationality.

print("\n--- Q9: Voting Eligibility ---")

age = int(input("Enter your age: "))
nationality = input("Enter your nationality: ")

eligible = age >= 18 and nationality.lower() == "indian"

print("Eligible for voting:", eligible)


# Q10. Check positive and even, negative or odd.

print("\n--- Q10: Positive, Negative and Even, Odd ---")

number = int(input("Enter a number: "))

print("Positive and even:", number > 0 and number % 2 == 0)
print("Negative or odd:", number < 0 or number % 2 != 0)


# Q11. Check whether student passed all subjects.

print("\n--- Q11: Student Pass or Fail ---")

mark1 = float(input("Enter subject 1 marks: "))
mark2 = float(input("Enter subject 2 marks: "))
mark3 = float(input("Enter subject 3 marks: "))

passed = mark1 >= 35 and mark2 >= 35 and mark3 >= 35

print("Student passed:", passed)


# Q12. Check leap year.

print("\n--- Q12: Leap Year Checker ---")

year = int(input("Enter a year: "))

leap_year = (year % 400 == 0) or (
    year % 4 == 0 and year % 100 != 0
)

print("Is leap year:", leap_year)


# ============================================================
# SECTION 4: MEMBERSHIP OPERATORS
# ============================================================

# Q13. Check whether a character exists in a string.

print("\n--- Q13: Character Membership ---")

text = input("Enter a string: ")
character = input("Enter a character: ")

print("Character exists:", character in text)


# Q14. Check allowed username.

print("\n--- Q14: Username Checker ---")

allowed_usernames = ["admin", "john", "alice", "python"]

username = input("Enter username: ")

print("Username allowed:", username in allowed_usernames)


# Q15. Check whether student exists in dictionary.

print("\n--- Q15: Dictionary Membership ---")

students = {
    "Rahul": 85,
    "Priya": 90,
    "Amit": 78,
    "Sneha": 95
}

name = input("Enter student name: ")

print("Student exists:", name in students)


# ============================================================
# SECTION 5: IDENTITY OPERATORS
# ============================================================

# Q16. Compare lists using == and is.

print("\n--- Q16: Identity Operators ---")

list1 = [10, 20, 30]
list2 = list1
list3 = [10, 20, 30]

print("list1 == list2:", list1 == list2)
print("list1 is list2:", list1 is list2)

print("list1 == list3:", list1 == list3)
print("list1 is list3:", list1 is list3)

# Observation:
# == checks whether values are equal.
# is checks whether both variables reference the same object.


# Q17. Check None using identity operator.

print("\n--- Q17: None Identity Check ---")

value = None

print("Value is None:", value is None)


# ============================================================
# SECTION 6: BUILT-IN FUNCTIONS
# ============================================================

# Q18. Absolute value using abs().

print("\n--- Q18: Absolute Value ---")

number = float(input("Enter a number: "))

print("Absolute value:", abs(number))


# Q19. Round floating-point number.

print("\n--- Q19: Round Function ---")

number = float(input("Enter a decimal number: "))

print("Nearest integer:", round(number))
print("Two decimal places:", round(number, 2))


# Q20. Quotient and remainder using divmod().

print("\n--- Q20: Divmod Function ---")

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

if b != 0:
    quotient, remainder = divmod(a, b)

    print("Quotient:", quotient)
    print("Remainder:", remainder)
else:
    print("Division by zero is not allowed.")


# Q21. Calculate power using pow().

print("\n--- Q21: Power Function ---")

base = int(input("Enter base: "))
exponent = int(input("Enter exponent: "))

print("Power:", pow(base, exponent))

modulus = int(input("Enter modulus: "))

if modulus != 0:
    print("Power with modulus:", pow(base, exponent, modulus))
else:
    print("Modulus cannot be zero.")


# Q22. Sum of five numbers using sum().

print("\n--- Q22: Sum of Five Numbers ---")

numbers = []

for i in range(5):
    number = float(input(f"Enter number {i + 1}: "))
    numbers.append(number)

print("Numbers:", numbers)
print("Total sum:", sum(numbers))


# ============================================================
# SECTION 7: OPERATOR PRECEDENCE AND EXPRESSIONS
# ============================================================

# Q23. Evaluate expressions.

print("\n--- Q23: Operator Precedence ---")

print("a) 10 + 5 * 2 =", 10 + 5 * 2)
print("b) (10 + 5) * 2 =", (10 + 5) * 2)
print("c) 2 ** 3 ** 2 =", 2 ** 3 ** 2)
print("d) -2 ** 2 =", -2 ** 2)
print("e) (-2) ** 2 =", (-2) ** 2)

# Explanation:
# a) Multiplication happens before addition = 20
# b) Parentheses are evaluated first = 30
# c) Exponentiation is right-associative = 512
# d) Exponentiation happens before unary minus = -4
# e) Negative number is squared = 4


# Q24. Calculate average of three numbers.

print("\n--- Q24: Average Calculator ---")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

average = (a + b + c) / 3

print("Average:", average)


# Q25. Calculate area of circle.

print("\n--- Q25: Area of Circle ---")

pi = 3.14159

radius = float(input("Enter circle radius: "))

area = pi * radius ** 2

print("Area of circle:", area)


# ============================================================
# SECTION 8: SHORT-CIRCUIT EVALUATION AND EDGE CASES
# ============================================================

# Q26. Demonstrate short-circuit evaluation.

print("\n--- Q26: Short-Circuit Evaluation ---")

result1 = False and (10 / 0)
result2 = True or (10 / 0)

print("False and expression:", result1)
print("True or expression:", result2)

# Explanation:
# False and: Second operand is not evaluated.
# True or: Second operand is not evaluated.


# Q27. Assign default username using or.

print("\n--- Q27: Default Username ---")

username = input("Enter username: ")

username = username or "Guest"

print("Username:", username)


# Q28. Division with zero handling.

print("\n--- Q28: Division Calculator ---")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if b != 0:
    print("Division result:", a / b)
else:
    print("Error: Cannot divide by zero.")


# Q29. Predict and print expression outputs.

print("\n--- Q29: Logical Expression Outputs ---")

print("a) 0 or 10 =", 0 or 10)
print("b) 5 and 20 =", 5 and 20)
print("c) not 0 =", not 0)
print("d) not 5 =", not 5)
print('e) "" or "Python" =', "" or "Python")
print('"Hello" and "World" =', "Hello" and "World")


# ============================================================
# SECTION 9: MINI CHALLENGES
# ============================================================

# Q30. Simple Calculator.

print("\n--- Q30: Simple Calculator ---")

a = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, //, %, **): ")
b = float(input("Enter second number: "))

if operator == "+":
    print("Result:", a + b)

elif operator == "-":
    print("Result:", a - b)

elif operator == "*":
    print("Result:", a * b)

elif operator == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Error: Division by zero.")

elif operator == "//":
    if b != 0:
        print("Result:", a // b)
    else:
        print("Error: Division by zero.")

elif operator == "%":
    if b != 0:
        print("Result:", a % b)
    else:
        print("Error: Division by zero.")

elif operator == "**":
    print("Result:", a ** b)

else:
    print("Invalid operator!")


# Q31. Even or Odd Checker.

print("\n--- Q31: Even or Odd ---")

number = int(input("Enter an integer: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Q32. Time Converter.

print("\n--- Q32: Time Converter ---")

total_seconds = int(input("Enter total seconds: "))

hours = total_seconds // 3600
remaining = total_seconds % 3600

minutes = remaining // 60
seconds = remaining % 60

print("Hours:", hours)
print("Minutes:", minutes)
print("Seconds:", seconds)


# Q33. Shopping Bill Calculator.

print("\n--- Q33: Shopping Bill ---")

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount percentage: "))

total = price * quantity
discount_amount = total * discount / 100
final_amount = total - discount_amount

print("Total before discount:", total)
print("Discount amount:", discount_amount)
print("Final payable amount:", final_amount)


# Q34. Number Divisibility Checker.

print("\n--- Q34: Divisibility Checker ---")

number = int(input("Enter a number: "))

print("Divisible by 3:", number % 3 == 0)
print("Divisible by 5:", number % 5 == 0)
print("Divisible by both 3 and 5:", number % 3 == 0 and number % 5 == 0)


# Q35. Password Condition Checker.

print("\n--- Q35: Password Checker ---")

password = input("Enter your password: ")

length_valid = len(password) >= 8
contains_at = "@" in password
not_empty = password != ""

print("Length at least 8:", length_valid)
print("Contains @:", contains_at)
print("Not empty:", not_empty)

if length_valid and contains_at and not_empty:
    print("Password meets all conditions.")
else:
    print("Password does not meet all conditions.")


# Q36. Expression Challenge.

print("\n--- Q36: Expression Challenge ---")

a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))
c = float(input("Enter value of c: "))

denominator = b - a

if denominator != 0:
    result = (a + b) * c ** 2 / denominator
    print("Expression result:", result)
else:
    print("Error: Denominator cannot be zero.")


# ============================================================
# END OF DAY 03: OPERATORS AND EXPRESSIONS
# ============================================================

print("\nCongratulations! You completed Day 03.")
