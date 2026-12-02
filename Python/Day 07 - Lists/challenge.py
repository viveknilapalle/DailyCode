# Python List Mini Challenges

def q1():
    # Challenge 1: Expense Analyzer
    # Accept multiple expenses and calculate total, average, minimum and maximum
    expenses = []

    count = int(input("How many expenses do you want to enter? "))

    for i in range(count):
        amount = float(input(f"Enter expense {i + 1}: "))
        expenses.append(amount)

    if len(expenses) == 0:
        print("No expenses entered.")
        return

    total = 0
    minimum = expenses[0]
    maximum = expenses[0]

    for amount in expenses:
        total += amount

        if amount < minimum:
            minimum = amount

        if amount > maximum:
            maximum = amount

    average = total / len(expenses)

    print("Expenses:", expenses)
    print("Total expense:", total)
    print("Average expense:", average)
    print("Minimum expense:", minimum)
    print("Maximum expense:", maximum)


def q2():
    # Challenge 2: Shopping List
    # Allow a user to add products, remove products and view the current list
    shopping_list = []

    while True:
        print("\nShopping List Menu")
        print("1. Add product")
        print("2. Remove product")
        print("3. View shopping list")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            product = input("Enter product to add: ")
            shopping_list.append(product)
            print("Product added.")

        elif choice == "2":
            product = input("Enter product to remove: ")

            if product in shopping_list:
                shopping_list.remove(product)
                print("Product removed.")
            else:
                print("Product not found.")

        elif choice == "3":
            print("Current shopping list:", shopping_list)

        elif choice == "4":
            print("Exiting shopping list.")
            break

        else:
            print("Invalid choice. Please try again.")


def q3():
    # Challenge 3: Duplicate Finder
    # Display all values that occur more than once in a list
    values = [1, 2, 3, 2, 4, 5, 1, 6, 3, 3]
    duplicates = []

    for value in values:
        if values.count(value) > 1 and value not in duplicates:
            duplicates.append(value)

    print("Original list:", values)
    print("Duplicate values:", duplicates)


def q4():
    # Challenge 4: List Rotation
    # Rotate a list to the right by k positions
    numbers = [1, 2, 3, 4, 5, 6, 7]
    k = int(input("Enter number of positions to rotate right: "))

    if len(numbers) > 0:
        k = k % len(numbers)
        rotated_list = numbers[-k:] + numbers[:-k]
    else:
        rotated_list = numbers

    print("Original list:", numbers)
    print(f"List rotated right by {k} positions:", rotated_list)


def q5():
    # Challenge 5: Merge and Sort
    # Accept two lists, combine them and display the sorted result
    list1 = [5, 1, 9, 3]
    list2 = [8, 2, 7, 4]

    merged_list = list1 + list2
    sorted_list = sorted(merged_list)

    print("List 1:", list1)
    print("List 2:", list2)
    print("Merged list:", merged_list)
    print("Sorted merged list:", sorted_list)


def q6():
    # Challenge 6: Common Elements
    # Find the elements present in both lists without displaying duplicates in the result
    list1 = [1, 2, 3, 4, 5, 2]
    list2 = [3, 4, 5, 6, 7, 3]
    common_elements = []

    for value in list1:
        if value in list2 and value not in common_elements:
            common_elements.append(value)

    print("List 1:", list1)
    print("List 2:", list2)
    print("Common elements:", common_elements)


def q7():
    # Challenge 7: Frequency Counter
    # Count the frequency of every distinct element in a list
    values = ["apple", "banana", "apple", "orange", "banana", "apple"]
    frequencies = []

    for value in values:
        found = False

        for item in frequencies:
            if item[0] == value:
                item[1] += 1
                found = True
                break

        if not found:
            frequencies.append([value, 1])

    print("Original list:", values)
    print("Element frequencies:")

    for value, count in frequencies:
        print(value, ":", count)


def q8():
    # Challenge 8: Student Marks Analyzer
    # Store marks for multiple students and display each student's total and average
    students = []

    count = int(input("How many students do you want to enter? "))

    for i in range(count):
        name = input(f"Enter name of student {i + 1}: ")
        marks = []

        for subject in range(3):
            mark = float(input(f"Enter mark {subject + 1} for {name}: "))
            marks.append(mark)

        students.append([name] + marks)

    print("\nStudent Marks Report:")

    for student in students:
        name = student[0]
        marks = student[1:]
        total = 0

        for mark in marks:
            total += mark

        average = total / len(marks)

        print(name, "- Total:", total, "- Average:", average)


def q9():
    # Challenge 9: Top Three Values
    # Find the three largest distinct numbers in a list
    numbers = [10, 40, 20, 40, 30, 50, 50, 5]
    unique_numbers = []

    for number in numbers:
        if number not in unique_numbers:
            unique_numbers.append(number)

    # Sort unique numbers in descending order
    for i in range(len(unique_numbers)):
        for j in range(i + 1, len(unique_numbers)):
            if unique_numbers[i] < unique_numbers[j]:
                unique_numbers[i], unique_numbers[j] = unique_numbers[j], unique_numbers[i]

    print("Original list:", numbers)
    print("Top three distinct values:", unique_numbers[:3])


def q10():
    # Challenge 10: Expense Categories
    # Store expense categories and amounts in a nested list, then calculate the total for each category
    expenses = [
        ["Food", 500],
        ["Travel", 1200],
        ["Food", 300],
        ["Shopping", 800],
        ["Travel", 450],
        ["Shopping", 200]
    ]

    category_totals = []

    for expense in expenses:
        category = expense[0]
        amount = expense[1]
        found = False

        for item in category_totals:
            if item[0] == category:
                item[1] += amount
                found = True
                break

        if not found:
            category_totals.append([category, amount])

    print("Expense records:", expenses)
    print("\nTotal expense by category:")

    for category, total in category_totals:
        print(category, ":", total)


# ================= MAIN MENU =================

def main():
    challenges = {
        "1": q1,
        "2": q2,
        "3": q3,
        "4": q4,
        "5": q5,
        "6": q6,
        "7": q7,
        "8": q8,
        "9": q9,
        "10": q10
    }

    while True:
        print("\n===== PYTHON LIST MINI CHALLENGES =====")
        print("1. Expense Analyzer")
        print("2. Shopping List")
        print("3. Duplicate Finder")
        print("4. List Rotation")
        print("5. Merge and Sort")
        print("6. Common Elements")
        print("7. Frequency Counter")
        print("8. Student Marks Analyzer")
        print("9. Top Three Values")
        print("10. Expense Categories")
        print("0. Exit")

        choice = input("Enter challenge number: ")

        if choice == "0":
            print("Exiting program.")
            break

        elif choice in challenges:
            print("\n--- Running Challenge", choice, "---")
            challenges[choice]()

        else:
            print("Invalid challenge number. Please enter a number from 1 to 10.")


if __name__ == "__main__":
    main()