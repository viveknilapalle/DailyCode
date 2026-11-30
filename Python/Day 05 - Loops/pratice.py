"""
PYTHON LOOP PRACTICE — SOLUTIONS 1 TO 48

Each question is written as a separate function so you can practise,
read, and run solutions independently.
"""


# ============================================================
# SECTION A: BASIC for LOOPS AND range()
# ============================================================

def q1():
    for number in range(1, 21):
        print(number)


def q2():
    for number in range(2, 51, 2):
        print(number)


def q3():
    for number in range(1, 51, 2):
        print(number)


def q4():
    for number in range(10, 0, -1):
        print(number)


def q5():
    for number in range(5, 101, 5):
        print(number)


def q6():
    n = int(input("Enter n: "))
    for number in range(1, n + 1):
        print(number)


def q7():
    text = input("Enter a string: ")
    for character in text:
        print(character)


def q8():
    numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
    total = 0
    for number in numbers:
        total += number
    print("Sum:", total)


def q9():
    text = input("Enter a string: ")
    count = 0
    for character in text:
        count += 1
    print("Number of characters:", count)


def q10():
    n = int(input("Enter n: "))
    total = 0
    for number in range(1, n + 1):
        total += number
    print("Sum:", total)


# ============================================================
# SECTION B: while LOOPS
# ============================================================

def q11():
    number = 1
    while number <= 10:
        print(number)
        number += 1


def q12():
    number = 10
    while number >= 1:
        print(number)
        number -= 1


def q13():
    number = abs(int(input("Enter an integer: ")))
    if number == 0:
        count = 1
    else:
        count = 0
        while number > 0:
            number //= 10
            count += 1
    print("Number of digits:", count)


def q14():
    number = int(input("Enter an integer: "))
    sign = -1 if number < 0 else 1
    number = abs(number)
    reversed_number = 0

    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10

    print("Reversed number:", sign * reversed_number)


def q15():
    number = abs(int(input("Enter an integer: ")))
    digit_sum = 0

    while number > 0:
        digit_sum += number % 10
        number //= 10

    print("Sum of digits:", digit_sum)


def q16():
    correct_password = "python123"
    password = ""

    while password != correct_password:
        password = input("Enter password: ")
        if password != correct_password:
            print("Incorrect password. Try again.")

    print("Access granted!")


def q17():
    total = 0

    while True:
        number = int(input("Enter a number (0 to stop): "))
        if number == 0:
            break
        total += number

    print("Total:", total)


def q18():
    secret_number = 27
    guess = None

    while guess != secret_number:
        guess = int(input("Guess the secret number (1-100): "))
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")

    print("Correct! You guessed it.")


# ============================================================
# SECTION C: LOOP-CONTROL STATEMENTS
# ============================================================

def q19():
    for number in range(1, 21):
        if number == 12:
            break
        print(number)


def q20():
    for number in range(1, 21):
        if number % 3 == 0:
            continue
        print(number)


def q21():
    numbers = [10, 25, 30, 45, 50]
    target = int(input("Enter target value: "))

    for number in numbers:
        if number == target:
            print("Found:", target)
            break
    else:
        print("Target not found.")


def q22():
    while True:
        number = int(input("Enter a number (negative to stop): "))
        if number < 0:
            print("Negative number entered. Stopping.")
            break
        print("You entered:", number)


def q23():
    for number in range(1, 6):
        if number == 3:
            pass  # Placeholder: no action is performed.
        print("Current number:", number)
    print("The loop continued even when pass was executed.")


def q24():
    start = int(input("Enter range start: "))
    end = int(input("Enter range end: "))

    for number in range(start, end + 1):
        if number % 7 == 0 and number % 11 == 0:
            print("First number divisible by both 7 and 11:", number)
            break
    else:
        print("No such number found in this range.")


# ============================================================
# SECTION D: NESTED LOOPS AND PATTERNS
# ============================================================

def q25():
    for row in range(5):
        for column in range(5):
            print("*", end=" ")
        print()


def q26():
    for row in range(1, 6):
        for column in range(row):
            print("*", end=" ")
        print()


def q27():
    for row in range(5, 0, -1):
        for column in range(row):
            print("*", end=" ")
        print()


def q28():
    for row in range(1, 6):
        for number in range(1, row + 1):
            print(number, end=" ")
        print()


def q29():
    for row in range(1, 6):
        for column in range(row):
            print(row, end=" ")
        print()


def q30():
    height = 5
    for row in range(1, height + 1):
        for space in range(height - row):
            print(" ", end=" ")
        for star in range(row):
            print("*", end=" ")
        print()


def q31():
    for row in range(1, 11):
        for column in range(1, 11):
            print(f"{row * column:4}", end="")
        print()


def q32():
    for row in range(3):
        for column in range(3):
            print(f"({row}, {column})")


# ============================================================
# SECTION E: LOOP else
# ============================================================

def q33():
    items = ["apple", "banana", "mango", "orange"]
    target = input("Enter item to search for: ").strip().lower()

    for item in items:
        if item == target:
            print("Item found.")
            break
    else:
        print("Item not found.")


def q34():
    number = int(input("Enter an integer: "))

    if number <= 1:
        print("Not a prime number.")
        return

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            print("Not a prime number.")
            break
    else:
        print("Prime number.")


def q35():
    numbers = [int(x) for x in input("Enter numbers separated by spaces: ").split()]

    for number in numbers:
        if number < 0:
            print("The list contains a negative number.")
            break
    else:
        print("The list contains no negative numbers.")


def q36():
    text = input("Enter a string: ")
    target = input("Enter the character to search for: ")

    if len(target) != 1:
        print("Please enter exactly one character.")
        return

    for character in text:
        if character == target:
            print("Character found.")
            break
    else:
        print("Character is absent.")


# ============================================================
# SECTION F: PROBLEM-SOLVING CHALLENGES
# ============================================================

def q37():
    number = int(input("Enter a number: "))
    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")


def q38():
    number = int(input("Enter a non-negative integer: "))
    if number < 0:
        print("Factorial is not defined for negative integers.")
        return

    factorial = 1
    for value in range(1, number + 1):
        factorial *= value
    print("Factorial:", factorial)


def q39():
    number = int(input("Enter a non-negative integer: "))
    if number < 0:
        print("Factorial is not defined for negative integers.")
        return

    factorial = 1
    value = 1
    while value <= number:
        factorial *= value
        value += 1
    print("Factorial:", factorial)


def q40():
    number = int(input("Enter an integer: "))

    if number <= 1:
        print("Not a prime number.")
        return

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            print("Not a prime number.")
            return
        divisor += 1

    print("Prime number.")


def q41():
    limit = int(input("Print primes up to: "))

    if limit < 2:
        print("There are no prime numbers in this range.")
        return

    print("Prime numbers:")
    for number in range(2, limit + 1):
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                break
        else:
            print(number, end=" ")
    print()


def q42():
    number = int(input("Enter a positive integer: "))
    if number <= 0:
        print("Please enter a positive integer.")
        return

    print("Factors:")
    for divisor in range(1, number + 1):
        if number % divisor == 0:
            print(divisor, end=" ")
    print()


def q43():
    number = int(input("Enter a positive integer: "))
    if number <= 0:
        print("Please enter a positive integer.")
        return

    divisor_sum = 0
    for divisor in range(1, number):
        if number % divisor == 0:
            divisor_sum += divisor

    if divisor_sum == number:
        print("Perfect number.")
    else:
        print("Not a perfect number.")


def q44():
    number = int(input("Enter a non-negative integer: "))
    if number < 0:
        print("Please enter a non-negative integer.")
        return

    original = number
    digits = str(number)
    power = len(digits)
    armstrong_sum = 0

    for digit in digits:
        armstrong_sum += int(digit) ** power

    if armstrong_sum == original:
        print("Armstrong number.")
    else:
        print("Not an Armstrong number.")


def q45():
    terms = int(input("How many Fibonacci terms? "))
    if terms < 0:
        print("Please enter a non-negative number of terms.")
        return

    first, second = 0, 1
    for _ in range(terms):
        print(first, end=" ")
        first, second = second, first + second
    print()


def q46():
    first = int(input("Enter first positive integer: "))
    second = int(input("Enter second positive integer: "))

    if first <= 0 or second <= 0:
        print("Both numbers must be positive.")
        return

    a, b = first, second
    while b != 0:
        a, b = b, a % b

    print("GCD:", a)


def q47():
    text = input("Enter a string: ")
    vowels = "aeiouAEIOU"
    count = 0

    for character in text:
        if character in vowels:
            count += 1

    print("Number of vowels:", count)


def q48():
    while True:
        print("\\n===== MENU =====")
        print("1. Add two numbers")
        print("2. Check even or odd")
        print("3. Display numbers from 1 to n")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            first = float(input("Enter first number: "))
            second = float(input("Enter second number: "))
            print("Sum:", first + second)

        elif choice == "2":
            number = int(input("Enter an integer: "))
            if number % 2 == 0:
                print("Even number.")
            else:
                print("Odd number.")

        elif choice == "3":
            n = int(input("Enter n: "))
            for number in range(1, n + 1):
                print(number)

        elif choice == "4":
            print("Exiting menu. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# Map question numbers to their solution functions.
SOLUTIONS = {
    1: q1, 2: q2, 3: q3, 4: q4, 5: q5, 6: q6,
    7: q7, 8: q8, 9: q9, 10: q10,
    11: q11, 12: q12, 13: q13, 14: q14, 15: q15,
    16: q16, 17: q17, 18: q18,
    19: q19, 20: q20, 21: q21, 22: q22, 23: q23, 24: q24,
    25: q25, 26: q26, 27: q27, 28: q28, 29: q29, 30: q30,
    31: q31, 32: q32,
    33: q33, 34: q34, 35: q35, 36: q36,
    37: q37, 38: q38, 39: q39, 40: q40, 41: q41, 42: q42,
    43: q43, 44: q44, 45: q45, 46: q46, 47: q47, 48: q48,
}


def main():
    while True:
        print("\\n" + "=" * 50)
        print("PYTHON LOOP PRACTICE — QUESTIONS 1 TO 48")
        print("Enter a question number (1-48), or 0 to exit.")
        print("=" * 50)

        choice = input("Question number: ").strip()

        if not choice.isdigit():
            print("Please enter a valid whole number.")
            continue

        question_number = int(choice)

        if question_number == 0:
            print("Practice session finished. Keep coding!")
            break

        solution = SOLUTIONS.get(question_number)
        if solution is None:
            print("Please choose a number between 1 and 48.")
            continue

        print(f"\\n--- Running Question {question_number} ---")
        solution()


if __name__ == "__main__":
    main()
