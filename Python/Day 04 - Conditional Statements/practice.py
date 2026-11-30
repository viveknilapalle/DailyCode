"""
How to use:
1. Run this file: python conditional_practice.py
2. Enter a question number (1-36) to run that program.
3. Enter 0 to exit.
"""

# ============================================================
# SECTION A: BASIC if AND if-else
# ============================================================

def q1():
    """1. Take an integer and check whether it is positive. Print a message only when it is positive."""
    number = int(input("Enter an integer: "))
    if number > 0:
        print("The number is positive.")


def q2():
    """2. Take a number and determine whether it is zero or non-zero."""
    number = float(input("Enter a number: "))
    if number == 0:
        print("The number is zero.")
    else:
        print("The number is non-zero.")


def q3():
    """3. Take a person's age and determine whether they can vote (18 or above)."""
    age = int(input("Enter your age: "))
    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote yet.")


def q4():
    """4. Take a number and determine whether it is even or odd."""
    number = int(input("Enter an integer: "))
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")


def q5():
    """5. Take marks and display Pass if marks are at least 40; otherwise display Fail."""
    marks = float(input("Enter marks: "))
    if marks >= 40:
        print("Pass")
    else:
        print("Fail")


def q6():
    """6. Take a temperature and display a message if it is above 30 degrees."""
    temperature = float(input("Enter temperature in degrees: "))
    if temperature > 30:
        print("It is hot today.")


# ============================================================
# SECTION B: if-elif-else
# ============================================================

def q7():
    """7. Classify a number as positive, negative, or zero."""
    number = float(input("Enter a number: "))
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")
    else:
        print("Zero")


def q8():
    """8. Take a percentage and classify it into five performance categories."""
    percentage = float(input("Enter percentage (0-100): "))
    if not 0 <= percentage <= 100:
        print("Invalid percentage.")
    elif percentage >= 90:
        print("Excellent")
    elif percentage >= 75:
        print("Very Good")
    elif percentage >= 60:
        print("Good")
    elif percentage >= 40:
        print("Average")
    else:
        print("Needs Improvement")


def q9():
    """9. Take a day number from 1 to 7 and display the weekday. Handle other values."""
    day = int(input("Enter day number (1-7): "))
    if day == 1:
        print("Monday")
    elif day == 2:
        print("Tuesday")
    elif day == 3:
        print("Wednesday")
    elif day == 4:
        print("Thursday")
    elif day == 5:
        print("Friday")
    elif day == 6:
        print("Saturday")
    elif day == 7:
        print("Sunday")
    else:
        print("Invalid day number.")


def q10():
    """10. Take a month number from 1 to 12 and display the month's name."""
    month = int(input("Enter month number (1-12): "))
    months = {
        1: "January", 2: "February", 3: "March", 4: "April",
        5: "May", 6: "June", 7: "July", 8: "August",
        9: "September", 10: "October", 11: "November", 12: "December"
    }
    if month in months:
        print(months[month])
    else:
        print("Invalid month number.")


def q11():
    """11. Take one character and classify it as a vowel, consonant, or invalid input."""
    char = input("Enter one English alphabet character: ")
    if len(char) != 1 or not char.isalpha() or not char.isascii():
        print("Invalid input.")
    elif char.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")


def q12():
    """12. Classify age as child, teenager, adult, or senior. Boundaries: 0-12, 13-19, 20-59, 60+."""
    age = int(input("Enter age: "))
    if age < 0:
        print("Invalid age.")
    elif age <= 12:
        print("Child")
    elif age <= 19:
        print("Teenager")
    elif age <= 59:
        print("Adult")
    else:
        print("Senior")


# ============================================================
# SECTION C: NESTED CONDITIONS
# ============================================================

def q13():
    """13. Allow entry only if age is at least 18 and the person has an identity card. Use nested conditions."""
    age = int(input("Enter age: "))
    if age >= 18:
        has_card = input("Do you have an identity card? (yes/no): ").strip().lower()
        if has_card == "yes":
            print("Entry allowed.")
        else:
            print("Entry denied: identity card required.")
    else:
        print("Entry denied: you must be at least 18.")


def q14():
    """14. Validate marks (0-100), then determine pass or fail."""
    marks = float(input("Enter marks (0-100): "))
    if 0 <= marks <= 100:
        if marks >= 40:
            print("Pass")
        else:
            print("Fail")
    else:
        print("Invalid marks. Marks must be between 0 and 100.")


def q15():
    """15. Check username first; only if correct, check password. Sample credentials are learner and python123."""
    correct_username = "learner"
    correct_password = "python123"
    username = input("Enter username: ")
    if username == correct_username:
        password = input("Enter password: ")
        if password == correct_password:
            print("Login successful.")
        else:
            print("Incorrect password.")
    else:
        print("Incorrect username.")


def q16():
    """16. Validate three subject marks (0-100), then check whether all are at least 35."""
    marks = []
    for subject in range(1, 4):
        marks.append(float(input(f"Enter marks for subject {subject}: ")))

    if all(0 <= mark <= 100 for mark in marks):
        if all(mark >= 35 for mark in marks):
            print("Passed all subjects.")
        else:
            print("Failed: you need at least 35 in each subject.")
    else:
        print("Invalid marks. Every subject mark must be between 0 and 100.")


# ============================================================
# SECTION D: TRUTHY AND FALSY VALUES
# ============================================================

def q17():
    """17. Print the values 0, 1, empty string, Python, empty list and [1, 2] with their bool() results."""
    values = [0, 1, "", "Python", [], [1, 2]]
    for value in values:
        print(f"Value: {value!r:12} | bool(value): {bool(value)}")


def q18():
    """18. Take a username. If it is an empty string, ask the user to enter one."""
    username = input("Enter username: ")
    if not username:
        username = input("Username cannot be empty. Please enter a username: ")
    print("Username:", username)


def q19():
    """19. Create an empty list and check whether it contains any items."""
    items = []
    if items:
        print("The list contains items.")
    else:
        print("The list is empty.")


def q20():
    """20. Assign None and compare an explicit None check with a truthiness check."""
    value = None
    if value is None:
        print("value is None.")
    else:
        print("value is not None.")

    if value:
        print("value is truthy.")
    else:
        print("value is falsy.")
    print("Note: checking 'is None' tests for None specifically; truthiness also treats values like 0, '', and [] as false.")


# ============================================================
# SECTION E: CONDITIONAL EXPRESSIONS (TERNARY EXPRESSIONS)
# ============================================================

def q21():
    """21. Use a conditional expression to determine whether a number is even or odd."""
    number = int(input("Enter an integer: "))
    result = "Even" if number % 2 == 0 else "Odd"
    print(result)


def q22():
    """22. Use a conditional expression to find the greater of two numbers."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    result = a if a > b else b
    if a == b:
        print("Both numbers are equal.")
    else:
        print("Greater number:", result)


def q23():
    """23. Use a conditional expression to classify a number as positive or non-positive."""
    number = float(input("Enter a number: "))
    result = "Positive" if number > 0 else "Non-positive"
    print(result)


def q24():
    """24. Use a conditional expression to assign Pass or Fail based on marks (pass mark: 40)."""
    marks = float(input("Enter marks: "))
    result = "Pass" if marks >= 40 else "Fail"
    print(result)


def q25():
    """25. Take age and use a conditional expression to assign Adult or Minor."""
    age = int(input("Enter age: "))
    result = "Adult" if age >= 18 else "Minor"
    print(result)


# ============================================================
# SECTION F: PROBLEM-SOLVING CHALLENGES
# ============================================================

def q26():
    """26. Grade calculator. Validate marks; scale: 90-100 A, 80-89 B, 70-79 C, 60-69 D, below 60 F."""
    marks = float(input("Enter marks (0-100): "))
    if not 0 <= marks <= 100:
        print("Invalid marks.")
    elif marks >= 90:
        print("Grade: A")
    elif marks >= 80:
        print("Grade: B")
    elif marks >= 70:
        print("Grade: C")
    elif marks >= 60:
        print("Grade: D")
    else:
        print("Grade: F")


def q27():
    """27. Find the greatest of three numbers and handle equal values."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))
    greatest = max(a, b, c)
    print("Greatest value:", greatest)
    if a == b == c:
        print("All three numbers are equal.")
    elif (a == greatest) + (b == greatest) + (c == greatest) > 1:
        print("The greatest value is shared by multiple numbers.")
    else:
        print("There is one greatest number.")


def q28():
    """28. Check whether three positive side lengths form a valid triangle."""
    a = float(input("Enter first side: "))
    b = float(input("Enter second side: "))
    c = float(input("Enter third side: "))
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        print("These sides form a valid triangle.")
    else:
        print("These sides do not form a valid triangle.")


def q29():
    """29. If valid, classify a triangle as equilateral, isosceles, or scalene."""
    a = float(input("Enter first side: "))
    b = float(input("Enter second side: "))
    c = float(input("Enter third side: "))
    if not (a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a):
        print("Invalid triangle.")
    elif a == b == c:
        print("Equilateral triangle")
    elif a == b or a == c or b == c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")


def q30():
    """30. Electricity bill using progressive slabs: first 100 units Rs 1.5/unit; next 100 Rs 2.5/unit; above 200 Rs 4/unit."""
    units = float(input("Enter electricity units consumed: "))
    if units < 0:
        print("Units cannot be negative.")
    elif units <= 100:
        bill = units * 1.5
        print(f"Electricity bill: Rs. {bill:.2f}")
    elif units <= 200:
        bill = 100 * 1.5 + (units - 100) * 2.5
        print(f"Electricity bill: Rs. {bill:.2f}")
    else:
        bill = 100 * 1.5 + 100 * 2.5 + (units - 200) * 4
        print(f"Electricity bill: Rs. {bill:.2f}")


def q31():
    """31. Determine whether a year is a leap year."""
    year = int(input("Enter year: "))
    if year <= 0:
        print("Enter a valid positive year.")
    elif year % 400 == 0:
        print("Leap year")
    elif year % 100 == 0:
        print("Not a leap year")
    elif year % 4 == 0:
        print("Leap year")
    else:
        print("Not a leap year")


def q32():
    """32. Determine whether a number is divisible by both 3 and 5, only one, or neither."""
    number = int(input("Enter an integer: "))
    by_3 = number % 3 == 0
    by_5 = number % 5 == 0
    if by_3 and by_5:
        print("Divisible by both 3 and 5.")
    elif by_3 or by_5:
        print("Divisible by only one of 3 and 5.")
    else:
        print("Divisible by neither 3 nor 5.")


def q33():
    """33. Take three numbers and display the smallest. Handle ties."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))
    smallest = min(a, b, c)
    print("Smallest value:", smallest)
    if a == b == c:
        print("All three numbers are equal.")
    elif (a == smallest) + (b == smallest) + (c == smallest) > 1:
        print("The smallest value is shared by multiple numbers.")
    else:
        print("There is one smallest number.")


def q34():
    """34. Login check with predefined credentials; report incorrect username and password separately."""
    correct_username = "admin"
    correct_password = "admin123"
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username != correct_username:
        print("Incorrect username.")
    elif password != correct_password:
        print("Incorrect password.")
    else:
        print("Login successful.")


def q35():
    """35. Classify one character as uppercase, lowercase, digit, or special character."""
    char = input("Enter one character: ")
    if len(char) != 1:
        print("Please enter exactly one character.")
    elif char.isupper() and char.isascii():
        print("Uppercase letter")
    elif char.islower() and char.isascii():
        print("Lowercase letter")
    elif char.isdigit() and char.isascii():
        print("Digit")
    else:
        print("Special character")


def q36():
    """36. Shipping calculator: free if order >= Rs. 1000 and distance <= 10 km; otherwise Rs. 50 base + Rs. 10/km beyond 5 km."""
    amount = float(input("Enter order amount (Rs.): "))
    distance = float(input("Enter delivery distance (km): "))

    if amount < 0 or distance < 0:
        print("Order amount and distance cannot be negative.")
    elif amount >= 1000 and distance <= 10:
        print("Shipping is free.")
        print("Total payable: Rs.", f"{amount:.2f}")
    else:
        shipping = 50 + max(0, distance - 5) * 10
        print(f"Shipping cost: Rs. {shipping:.2f}")
        print(f"Total payable: Rs. {amount + shipping:.2f}")


# Question number -> function
PROGRAMS = {
    1: q1, 2: q2, 3: q3, 4: q4, 5: q5, 6: q6,
    7: q7, 8: q8, 9: q9, 10: q10, 11: q11, 12: q12,
    13: q13, 14: q14, 15: q15, 16: q16,
    17: q17, 18: q18, 19: q19, 20: q20,
    21: q21, 22: q22, 23: q23, 24: q24, 25: q25,
    26: q26, 27: q27, 28: q28, 29: q29, 30: q30,
    31: q31, 32: q32, 33: q33, 34: q34, 35: q35, 36: q36
}

QUESTION_TITLES = {
    1: "Positive number check", 2: "Zero or non-zero", 3: "Voting eligibility",
    4: "Even or odd", 5: "Pass or fail", 6: "Temperature above 30",
    7: "Positive, negative, or zero", 8: "Percentage categories",
    9: "Weekday from number", 10: "Month from number",
    11: "Vowel, consonant, or invalid", 12: "Age category",
    13: "Age and identity-card entry check", 14: "Validate marks and pass/fail",
    15: "Nested username/password check", 16: "Validate three subject marks",
    17: "Truthy and falsy values", 18: "Empty username check",
    19: "Check whether a list is empty", 20: "None versus truthiness",
    21: "Even or odd using conditional expression", 22: "Greater of two using conditional expression",
    23: "Positive or non-positive using conditional expression",
    24: "Pass/fail using conditional expression", 25: "Adult/minor using conditional expression",
    26: "Grade calculator", 27: "Greatest of three with ties",
    28: "Valid triangle check", 29: "Triangle classification",
    30: "Electricity bill calculator", 31: "Leap year check",
    32: "Divisibility by 3 and 5", 33: "Smallest of three with ties",
    34: "Login validation", 35: "Character classification",
    36: "Shipping cost calculator"
}


def main():
    while True:
        print("\n" + "=" * 58)
        print("PYTHON CONDITIONAL STATEMENTS - PRACTICE MENU")
        print("=" * 58)
        for section, start, end in [
            ("A. Basic if and if-else", 1, 6),
            ("B. if-elif-else", 7, 12),
            ("C. Nested conditions", 13, 16),
            ("D. Truthy and falsy values", 17, 20),
            ("E. Conditional expressions", 21, 25),
            ("F. Problem-solving challenges", 26, 36),
        ]:
            print(f"\n{section}")
            for number in range(start, end + 1):
                print(f"  {number:2}. {QUESTION_TITLES[number]}")

        print("\nEnter 1-36 to run a program, or 0 to exit.")
        choice = input("Your choice: ").strip()

        if choice == "0":
            print("Keep practising. Goodbye!")
            break

        if not choice.isdigit() or int(choice) not in PROGRAMS:
            print("Invalid choice. Please enter a number from 1 to 36.")
            continue

        number = int(choice)
        print(f"\nQUESTION {number}: {QUESTION_TITLES[number]}")
        print("-" * 58)
        try:
            PROGRAMS[number]()
        except ValueError:
            print("Invalid input. Please enter the expected numeric value.")
        except Exception as error:
            print("Something went wrong:", error)

        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    main()
