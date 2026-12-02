# Python List Practice Programs
# Each question is a separate function: q1(), q2(), ... q40()
# Run the file and enter the question number you want to execute.

def q1():
    # Create a list of five integer values and print the complete list
    numbers = [10, 20, 30, 40, 50]
    print("List of integers:", numbers)


def q2():
    # Create a list of five programming languages and print its length
    languages = ["Python", "Java", "C++", "JavaScript", "SQL"]
    print("Number of languages:", len(languages))


def q3():
    # Create a list containing an integer, float, string and boolean
    mixed = [25, 3.14, "Python", True]
    print("Mixed-type list:", mixed)


def q4():
    # Print the first, third and last elements of a list
    items = ["apple", "banana", "mango", "orange", "grape"]
    print("First element:", items[0])
    print("Third element:", items[2])
    print("Last element:", items[-1])


def q5():
    # Print the elements of a list using negative indexing
    items = ["apple", "banana", "mango", "orange", "grape"]
    print("Last element:", items[-1])
    print("Second-last element:", items[-2])
    print("Third-last element:", items[-3])


def q6():
    # Update the second element of a list
    fruits = ["apple", "banana", "mango"]
    fruits[1] = "orange"
    print("Updated list:", fruits)


def q7():
    # Create a list of ten numbers and print its first five elements using slicing
    ten_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("First five elements:", ten_numbers[:5])


def q8():
    # Print every second element of a list
    ten_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("Every second element:", ten_numbers[::2])


def q9():
    # Reverse a list using slicing
    ten_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("Reversed list:", ten_numbers[::-1])


def q10():
    # Check whether a given value exists in a list using 'in'
    ten_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    value = int(input("Enter a number to search: "))

    if value in ten_numbers:
        print(value, "exists in the list.")
    else:
        print(value, "does not exist in the list.")


def q11():
    # Create an empty list and add five numbers using append()
    numbers = []

    for n in [1, 2, 3, 4, 5]:
        numbers.append(n)

    print("List after append():", numbers)


def q12():
    # Add all elements of one list to another using extend()
    list1 = [1, 2, 3]
    list2 = [4, 5, 6]

    list1.extend(list2)
    print("List after extend():", list1)


def q13():
    # Insert a new element at the beginning of a list
    colors = ["red", "green", "blue"]
    colors.insert(0, "yellow")
    print("List after inserting at beginning:", colors)


def q14():
    # Insert an element at a user-specified index
    values = [10, 20, 30, 40]
    index = int(input("Enter index to insert at: "))
    value = int(input("Enter value to insert: "))

    values.insert(index, value)
    print("Updated list:", values)


def q15():
    # Remove a particular value using remove()
    animals = ["cat", "dog", "cow", "dog"]
    value = input("Enter value to remove: ")

    if value in animals:
        animals.remove(value)
        print("Updated list:", animals)
    else:
        print("Value not found in the list.")


def q16():
    # Remove the last element using pop() and display the removed value
    marks = [80, 90, 70, 60]
    removed_value = marks.pop()

    print("Removed value:", removed_value)
    print("Updated list:", marks)


def q17():
    # Ask the user for an index and remove the element at that index
    data = [5, 10, 15, 20, 25]
    index = int(input("Enter index to remove: "))

    if 0 <= index < len(data):
        removed_value = data.pop(index)
        print("Removed value:", removed_value)
        print("Updated list:", data)
    else:
        print("Invalid index.")


def q18():
    # Remove all elements from a list using clear()
    numbers = [1, 2, 3, 4, 5]
    numbers.clear()
    print("List after clear():", numbers)


def q19():
    # Create a list with duplicate values and remove one occurrence of a chosen value
    duplicate_list = [1, 2, 2, 3, 4, 2]
    value = int(input("Enter value to remove one occurrence of: "))

    if value in duplicate_list:
        duplicate_list.remove(value)
        print("Updated list:", duplicate_list)
    else:
        print("Value not found in the list.")


def q20():
    # Menu-driven program to add, remove and display items in a shopping list
    shopping_list = []

    while True:
        print("\nShopping List Menu")
        print("1. Add item")
        print("2. Remove item")
        print("3. Display shopping list")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            item = input("Enter item to add: ")
            shopping_list.append(item)
            print("Item added.")

        elif choice == "2":
            item = input("Enter item to remove: ")

            if item in shopping_list:
                shopping_list.remove(item)
                print("Item removed.")
            else:
                print("Item not found.")

        elif choice == "3":
            print("Shopping list:", shopping_list)

        elif choice == "4":
            print("Exiting shopping list program.")
            break

        else:
            print("Invalid choice. Please try again.")


def q21():
    # Print every element of a list using a for loop
    names = ["Amit", "Priya", "Rahul", "Sneha"]

    print("Elements using for loop:")
    for name in names:
        print(name)


def q22():
    # Print each list element with its index using enumerate()
    names = ["Amit", "Priya", "Rahul", "Sneha"]

    print("Elements with indexes:")
    for index, name in enumerate(names):
        print(index, name)


def q23():
    # Calculate the sum of all numbers without using sum()
    numbers = [10, 20, 30, 40, 50]
    total = 0

    for n in numbers:
        total += n

    print("Sum of numbers:", total)


def q24():
    # Count how many even and odd numbers are present in a list
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]
    even_count = 0
    odd_count = 0

    for n in numbers:
        if n % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    print("Even numbers:", even_count)
    print("Odd numbers:", odd_count)


def q25():
    # Find the largest and smallest numbers without using max() or min()
    numbers = [34, 12, 89, 5, 67, 23]
    largest = numbers[0]
    smallest = numbers[0]

    for n in numbers:
        if n > largest:
            largest = n

        if n < smallest:
            smallest = n

    print("Largest number:", largest)
    print("Smallest number:", smallest)


def q26():
    # Count how many times a user-provided value appears in a list
    numbers = [1, 2, 3, 2, 4, 2, 5]
    value = int(input("Enter value to count: "))
    count = 0

    for n in numbers:
        if n == value:
            count += 1

    print("Count:", count)


def q27():
    # Create a new list containing only positive numbers
    numbers = [-5, 10, -3, 8, 0, 15, -20]
    positive_numbers = []

    for n in numbers:
        if n > 0:
            positive_numbers.append(n)

    print("Positive numbers:", positive_numbers)


def q28():
    # Create a new list containing only numbers divisible by both 2 and 3
    numbers = [1, 6, 12, 15, 18, 24, 30, 7]
    divisible_by_6 = []

    for n in numbers:
        if n % 2 == 0 and n % 3 == 0:
            divisible_by_6.append(n)

    print("Numbers divisible by both 2 and 3:", divisible_by_6)


def q29():
    # Calculate the average of a list of numbers, handling an empty list safely
    numbers = [10, 20, 30, 40]

    if len(numbers) == 0:
        print("Cannot calculate average of an empty list.")
    else:
        total = 0

        for n in numbers:
            total += n

        average = total / len(numbers)
        print("Average:", average)


def q30():
    # Find the second-largest distinct number in a list
    numbers = [10, 40, 20, 40, 30, 50]
    unique_numbers = []

    for n in numbers:
        if n not in unique_numbers:
            unique_numbers.append(n)

    # Sort manually in descending order
    for i in range(len(unique_numbers)):
        for j in range(i + 1, len(unique_numbers)):
            if unique_numbers[i] < unique_numbers[j]:
                unique_numbers[i], unique_numbers[j] = unique_numbers[j], unique_numbers[i]

    if len(unique_numbers) >= 2:
        print("Second-largest distinct number:", unique_numbers[1])
    else:
        print("Not enough distinct numbers to find second largest.")


def q31():
    # Sort a list in ascending order using sort()
    numbers = [50, 10, 40, 20, 30]
    numbers.sort()
    print("Ascending order:", numbers)


def q32():
    # Sort a list in descending order
    numbers = [50, 10, 40, 20, 30]
    numbers.sort(reverse=True)
    print("Descending order:", numbers)


def q33():
    # Use sorted() to create a sorted copy while keeping original unchanged
    original = [9, 1, 7, 3, 5]
    sorted_copy = sorted(original)

    print("Original list:", original)
    print("Sorted copy:", sorted_copy)


def q34():
    # Sort a list of words by their length
    words = ["python", "is", "powerful", "and", "easy"]
    words.sort(key=len)
    print("Words sorted by length:", words)


def q35():
    # Create a nested list representing three students and their marks in three subjects
    students = [
        ["Amit", 85, 90, 78],
        ["Priya", 92, 88, 95],
        ["Rahul", 70, 75, 80]
    ]

    print("Nested student list:", students)


def q36():
    # Print the marks of the second student
    students = [
        ["Amit", 85, 90, 78],
        ["Priya", 92, 88, 95],
        ["Rahul", 70, 75, 80]
    ]

    print("Marks of second student:", students[1][1:])


def q37():
    # Calculate the total marks for each student in a nested list
    students = [
        ["Amit", 85, 90, 78],
        ["Priya", 92, 88, 95],
        ["Rahul", 70, 75, 80]
    ]

    print("Total marks for each student:")

    for student in students:
        name = student[0]
        marks = student[1:]
        total = 0

        for mark in marks:
            total += mark

        print(name, ":", total)


def q38():
    # Find the sum of all values in a two-dimensional list
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    total = 0

    for row in matrix:
        for value in row:
            total += value

    print("Sum of all values in 2D list:", total)


def q39():
    # Create a 3 x 3 matrix and print it row by row
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    print("Matrix row by row:")

    for row in matrix:
        print(row)


def q40():
    # Update a particular element in a nested list
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    row_index = 1
    column_index = 2
    matrix[row_index][column_index] = 99

    print("Updated matrix:")

    for row in matrix:
        print(row)


# ================= MAIN MENU =================

def main():
    questions = {
        "1": q1, "2": q2, "3": q3, "4": q4, "5": q5,
        "6": q6, "7": q7, "8": q8, "9": q9, "10": q10,
        "11": q11, "12": q12, "13": q13, "14": q14, "15": q15,
        "16": q16, "17": q17, "18": q18, "19": q19, "20": q20,
        "21": q21, "22": q22, "23": q23, "24": q24, "25": q25,
        "26": q26, "27": q27, "28": q28, "29": q29, "30": q30,
        "31": q31, "32": q32, "33": q33, "34": q34, "35": q35,
        "36": q36, "37": q37, "38": q38, "39": q39, "40": q40
    }

    while True:
        print("\n===== PYTHON LIST PROGRAMS =====")
        print("Enter a question number from 1 to 40 to run that question.")
        print("Enter 0 to exit.")

        choice = input("Enter question number: ")

        if choice == "0":
            print("Exiting program.")
            break

        elif choice in questions:
            print("\n--- Running Question", choice, "---")
            questions[choice]()

        else:
            print("Invalid question number. Please enter a number from 1 to 40.")


if __name__ == "__main__":
    main()