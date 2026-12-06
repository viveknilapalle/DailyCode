# Type "q" to quit.

from itertools import islice


# ---------- A. Basic function practice ----------

def q1():
    """Create a list of ten numbers and find its length using len()."""
    numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    print("List:", numbers)
    print("Length:", len(numbers))


def q2():
    """Calculate the sum of all elements in a list using sum()."""
    numbers = [5, 10, 15, 20, 25]
    print("List:", numbers)
    print("Sum:", sum(numbers))


def q3():
    """Find the smallest and largest values using min() and max()."""
    numbers = [34, 12, 89, 5, 67, 23]
    print("List:", numbers)
    print("Smallest:", min(numbers))
    print("Largest:", max(numbers))


def q4():
    """Calculate the average using sum() and len()."""
    numbers = [10, 20, 30, 40, 50]
    average = sum(numbers) / len(numbers)
    print("List:", numbers)
    print("Average:", average)


def q5():
    """Find the length of each word in a list of strings."""
    words = ["apple", "banana", "kiwi", "orange"]
    print("Words:", words)

    for word in words:
        print(f"{word}: {len(word)} characters")


def q6():
    """Sort a list of integers in ascending order."""
    numbers = [45, 12, 78, 3, 29, 56]
    print("Original:", numbers)
    print("Ascending:", sorted(numbers))


def q7():
    """Sort a list of integers in descending order."""
    numbers = [45, 12, 78, 3, 29, 56]
    print("Original:", numbers)
    print("Descending:", sorted(numbers, reverse=True))


def q8():
    """Sort a list of names alphabetically."""
    names = ["Ravi", "Anita", "Mohan", "Kiran", "Priya"]
    print("Original:", names)
    print("Alphabetical:", sorted(names))


def q9():
    """Reverse a list using reversed()."""
    numbers = [1, 2, 3, 4, 5]
    print("Original:", numbers)
    print("Reversed:", list(reversed(numbers)))


def q10():
    """Reverse a string using reversed() and join()."""
    text = "Python"
    reversed_text = "".join(reversed(text))
    print("Original:", text)
    print("Reversed:", reversed_text)


# ---------- B. any() and all() practice ----------

def q11():
    """Check whether a list contains at least one negative number."""
    numbers = [4, 8, -2, 15, 7]
    result = any(number < 0 for number in numbers)
    print("Numbers:", numbers)
    print("Contains a negative number:", result)


def q12():
    """Check whether all numbers in a list are positive."""
    numbers = [4, 8, 2, 15, 7]
    result = all(number > 0 for number in numbers)
    print("Numbers:", numbers)
    print("All numbers are positive:", result)


def q13():
    """Check whether any student scored below 35."""
    marks = [78, 92, 34, 65, 88]
    result = any(mark < 35 for mark in marks)
    print("Marks:", marks)
    print("Any student scored below 35:", result)


def q14():
    """Check whether all marks are between 0 and 100."""
    marks = [45, 78, 100, 0, 66]
    result = all(0 <= mark <= 100 for mark in marks)
    print("Marks:", marks)
    print("All marks are between 0 and 100:", result)


def q15():
    """Check whether all strings are non-empty after stripping whitespace."""
    words = ["  Python  ", "Java", "   ", "C++"]
    result = all(word.strip() != "" for word in words)
    print("Words:", words)
    print("All strings are non-empty after stripping:", result)


def q16():
    """Check whether any word has more than ten characters."""
    words = ["apple", "programming", "code", "developer"]
    result = any(len(word) > 10 for word in words)
    print("Words:", words)
    print("Any word has more than 10 characters:", result)


def q17():
    """Check whether all numbers in a list are even."""
    numbers = [2, 4, 6, 8, 10]
    result = all(number % 2 == 0 for number in numbers)
    print("Numbers:", numbers)
    print("All numbers are even:", result)


def q18():
    """Check whether at least one number is divisible by both 3 and 5."""
    numbers = [7, 15, 22, 30, 41]
    result = any(number % 3 == 0 and number % 5 == 0 for number in numbers)
    print("Numbers:", numbers)
    print("At least one number divisible by 3 and 5:", result)


# ---------- C. map() and filter() practice ----------

def q19():
    """Use map() to calculate the square of every number."""
    numbers = [1, 2, 3, 4, 5]
    squares = list(map(lambda number: number ** 2, numbers))
    print("Numbers:", numbers)
    print("Squares:", squares)


def q20():
    """Use map() to convert numeric strings into integers."""
    numeric_strings = ["10", "20", "30", "40"]
    integers = list(map(int, numeric_strings))
    print("Numeric strings:", numeric_strings)
    print("Integers:", integers)


def q21():
    """Use map() to convert Celsius temperatures into Fahrenheit."""
    celsius = [0, 25, 37, 100]
    fahrenheit = list(map(lambda c: (c * 9 / 5) + 32, celsius))
    print("Celsius:", celsius)
    print("Fahrenheit:", fahrenheit)


def q22():
    """Use map() to capitalize every name."""
    names = ["ravi", "anita", "mohan"]
    capitalized = list(map(str.capitalize, names))
    print("Names:", names)
    print("Capitalized:", capitalized)


def q23():
    """Use filter() to select all even numbers."""
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
    print("Numbers:", numbers)
    print("Even numbers:", even_numbers)


def q24():
    """Use filter() to select numbers greater than 50."""
    numbers = [10, 55, 72, 8, 90, 50]
    greater_than_50 = list(filter(lambda number: number > 50, numbers))
    print("Numbers:", numbers)
    print("Numbers greater than 50:", greater_than_50)


def q25():
    """Use filter() to select words with more than five characters."""
    words = ["cat", "elephant", "dog", "python", "sun"]
    long_words = list(filter(lambda word: len(word) > 5, words))
    print("Words:", words)
    print("Words with more than 5 characters:", long_words)


def q26():
    """Use filter() to select students who passed, where passing marks are 35."""
    students = [
        {"name": "Ravi", "marks": 82},
        {"name": "Anita", "marks": 34},
        {"name": "Mohan", "marks": 67},
        {"name": "Kiran", "marks": 25},
    ]
    passed_students = list(filter(lambda student: student["marks"] >= 35, students))
    print("Students:", students)
    print("Passed students:", passed_students)


def q27():
    """Use filter(None, values) to remove falsy values."""
    values = [0, "", None, "Python", [], 25, False]
    truthy_values = list(filter(None, values))
    print("Original values:", values)
    print("After removing falsy values:", truthy_values)


def q28():
    """Use map() with two lists to calculate corresponding element sums."""
    list1 = [1, 2, 3, 4]
    list2 = [10, 20, 30, 40]
    sums = list(map(lambda a, b: a + b, list1, list2))
    print("List 1:", list1)
    print("List 2:", list2)
    print("Corresponding sums:", sums)


# ---------- D. Numeric function practice ----------

def q29():
    """Use abs() to calculate the difference between two user-entered numbers."""
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))
    difference = abs(number1 - number2)
    print(f"Difference: {difference}")


def q30():
    """Round a floating-point number to two decimal places."""
    number = 3.14159
    print("Original number:", number)
    print("Rounded to 2 decimal places:", round(number, 2))


def q31():
    """Calculate the average of five numbers and round it to two decimals."""
    numbers = [12.5, 18.3, 22.7, 9.8, 15.6]
    average = round(sum(numbers) / len(numbers), 2)
    print("Numbers:", numbers)
    print("Average rounded to 2 decimals:", average)


def q32():
    """Use divmod() to convert total seconds into minutes and seconds."""
    total_seconds = int(input("Enter total seconds: "))
    minutes, seconds = divmod(total_seconds, 60)
    print(f"{total_seconds} seconds = {minutes} minutes and {seconds} seconds")


def q33():
    """Use divmod() to convert total days into weeks and remaining days."""
    total_days = int(input("Enter total days: "))
    weeks, days = divmod(total_days, 7)
    print(f"{total_days} days = {weeks} weeks and {days} days")


def q34():
    """Use divmod() to calculate complete groups and remaining items."""
    total_items = int(input("Enter total items: "))
    group_size = int(input("Enter group size: "))

    if group_size <= 0:
        print("Group size must be greater than 0.")
        return

    groups, remaining = divmod(total_items, group_size)
    print(f"{total_items} items can make {groups} complete groups of {group_size}, with {remaining} item(s) remaining.")


def q35():
    """Use isinstance() to check whether a value is an integer, float, string, or list."""
    value = input("Enter a value: ")

    # Try to interpret numeric input; otherwise keep it as a string.
    try:
        if "." in value:
            value = float(value)
        else:
            value = int(value)
    except ValueError:
        pass

    if isinstance(value, int):
        print(f"{value!r} is an integer.")
    elif isinstance(value, float):
        print(f"{value!r} is a float.")
    elif isinstance(value, str):
        print(f"{value!r} is a string.")
    elif isinstance(value, list):
        print(f"{value!r} is a list.")
    else:
        print("Unknown type.")


def q36():
    """Return whether a value is an integer or float, excluding Boolean values."""
    def check_number(value):
        if isinstance(value, bool):
            return "Boolean values are excluded."
        if isinstance(value, int):
            return "Integer"
        if isinstance(value, float):
            return "Float"
        return "Not an integer or float"

    test_values = [10, 10.5, True, False, "hello", [1, 2]]
    for value in test_values:
        print(f"{value!r}: {check_number(value)}")


# ---------- E. Practical data-processing tasks ----------

def q37():
    """Calculate total, average, minimum, and maximum product price."""
    prices = [250.50, 120.75, 499.99, 89.25, 310.00]
    total = sum(prices)
    average = total / len(prices)

    print("Prices:", prices)
    print(f"Total price: {total:.2f}")
    print(f"Average price: {average:.2f}")
    print(f"Minimum price: {min(prices):.2f}")
    print(f"Maximum price: {max(prices):.2f}")


def q38():
    """Create separate lists of passing and failing marks."""
    marks = [78, 34, 92, 25, 67, 35, 18, 88]
    passing = [mark for mark in marks if mark >= 35]
    failing = [mark for mark in marks if mark < 35]

    print("Marks:", marks)
    print("Passing marks:", passing)
    print("Failing marks:", failing)


def q39():
    """Apply a 15% discount to every price using map()."""
    prices = [100, 250, 400, 75]
    discounted_prices = list(map(lambda price: price * 0.85, prices))

    print("Original prices:", prices)
    print("Prices after 15% discount:", [round(price, 2) for price in discounted_prices])


def q40():
    """Create a list containing squares of only even numbers."""
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]
    even_numbers = filter(lambda number: number % 2 == 0, numbers)
    squares = list(map(lambda number: number ** 2, even_numbers))

    print("Numbers:", numbers)
    print("Squares of even numbers:", squares)


def q41():
    """Find the student with the highest marks using max() and key."""
    students = [
        {"name": "Ravi", "marks": 82},
        {"name": "Anita", "marks": 91},
        {"name": "Mohan", "marks": 76},
        {"name": "Kiran", "marks": 88},
    ]
    top_student = max(students, key=lambda student: student["marks"])
    print("Students:", students)
    print("Student with highest marks:", top_student)


def q42():
    """Sort employees by salary in descending order."""
    employees = [
        {"name": "Ravi", "salary": 50000},
        {"name": "Anita", "salary": 75000},
        {"name": "Mohan", "salary": 62000},
        {"name": "Kiran", "salary": 45000},
    ]
    sorted_employees = sorted(employees, key=lambda employee: employee["salary"], reverse=True)

    print("Employees sorted by salary (descending):")
    for employee in sorted_employees:
        print(employee)


def q43():
    """Find the shortest and longest word using min() and max() with key=len."""
    words = ["python", "is", "programming", "fun", "developer"]
    shortest_word = min(words, key=len)
    longest_word = max(words, key=len)

    print("Words:", words)
    print("Shortest word:", shortest_word)
    print("Longest word:", longest_word)


def q44():
    """Check whether all ages are within a valid range."""
    ages = [15, 22, 35, 18, 44]
    valid = all(0 <= age <= 120 for age in ages)
    print("Ages:", ages)
    print("All ages are within the valid range 0-120:", valid)


def q45():
    """Determine whether any transaction amount is negative."""
    transactions = [250, -75, 400, 120, -30]
    has_negative = any(amount < 0 for amount in transactions)
    print("Transactions:", transactions)
    print("Any negative transaction:", has_negative)


def q46():
    """Convert numeric strings to integers and calculate their total."""
    numeric_strings = ["10", "20", "30", "40", "50"]
    numbers = list(map(int, numeric_strings))
    total = sum(numbers)

    print("Numeric strings:", numeric_strings)
    print("Converted integers:", numbers)
    print("Total:", total)


def q47():
    """Find the top three scores without modifying the original list."""
    scores = [88, 95, 72, 60, 99, 83]
    top_three = sorted(scores, reverse=True)[:3]

    print("Original scores:", scores)
    print("Top three scores:", top_three)
    print("Original list unchanged:", scores)


def q48():
    """Calculate average and identify highest and lowest temperatures."""
    temperatures = [28.5, 32.1, 25.8, 30.4, 27.9]
    average = sum(temperatures) / len(temperatures)

    print("Temperatures:", temperatures)
    print(f"Average temperature: {average:.2f}")
    print("Highest temperature:", max(temperatures))
    print("Lowest temperature:", min(temperatures))


def q49():
    """Use map() to calculate differences between corresponding elements."""
    list1 = [20, 35, 50, 65]
    list2 = [5, 10, 15, 20]
    differences = list(map(lambda a, b: a - b, list1, list2))

    print("List 1:", list1)
    print("List 2:", list2)
    print("Differences:", differences)


def q50():
    """Use filter() and isinstance() to select only strings."""
    mixed_values = [1, "hello", 3.5, True, "world", [1, 2], None, "Python"]
    strings_only = list(filter(lambda value: isinstance(value, str), mixed_values))

    print("Mixed values:", mixed_values)
    print("Strings only:", strings_only)


# ---------- Program selector ----------

QUESTIONS = {
    "1": q1, "2": q2, "3": q3, "4": q4, "5": q5,
    "6": q6, "7": q7, "8": q8, "9": q9, "10": q10,
    "11": q11, "12": q12, "13": q13, "14": q14, "15": q15,
    "16": q16, "17": q17, "18": q18, "19": q19, "20": q20,
    "21": q21, "22": q22, "23": q23, "24": q24, "25": q25,
    "26": q26, "27": q27, "28": q28, "29": q29, "30": q30,
    "31": q31, "32": q32, "33": q33, "34": q34, "35": q35,
    "36": q36, "37": q37, "38": q38, "39": q39, "40": q40,
    "41": q41, "42": q42, "43": q43, "44": q44, "45": q45,
    "46": q46, "47": q47, "48": q48, "49": q49, "50": q50,
}


def main():
    print("Python Function Practice Program")
    print("Enter a question number from 1 to 50.")
    print("Type 'all' to run all questions, or 'q' to quit.")

    while True:
        choice = input("\nEnter question number: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        if choice == "all":
            for number in range(1, 51):
                function = QUESTIONS[str(number)]
                print("\n" + "=" * 50)
                print(f"Question {number}: {function.__doc__}")
                print("=" * 50)
                function()
            continue

        if choice in QUESTIONS:
            function = QUESTIONS[choice]
            print("\n" + "=" * 50)
            print(f"Question {choice}: {function.__doc__}")
            print("=" * 50)
            function()
        else:
            print("Invalid choice. Please enter a number from 1 to 50, 'all', or 'q'.")


if __name__ == "__main__":
    main()