# Python Set Mini Challenges

def q1():
    # Challenge 1: Remove Duplicates
    # Accept a list and display unique values
    values = input("Enter values separated by spaces: ").split()

    unique_values = []

    for value in values:
        if value not in unique_values:
            unique_values.append(value)

    print("Original list:", values)
    print("Unique values:", unique_values)


def q2():
    # Challenge 2: Common Elements
    # Accept two lists and display common unique elements
    list1 = input("Enter values for list 1 separated by spaces: ").split()
    list2 = input("Enter values for list 2 separated by spaces: ").split()

    common_elements = []

    for value in list1:
        if value in list2 and value not in common_elements:
            common_elements.append(value)

    print("List 1:", list1)
    print("List 2:", list2)
    print("Common unique elements:", common_elements)


def q3():
    # Challenge 3: Unique Visitors
    # Given two lists of visitor IDs, find the total number of unique visitors
    visitors_day1 = input("Enter visitor IDs for Day 1 separated by spaces: ").split()
    visitors_day2 = input("Enter visitor IDs for Day 2 separated by spaces: ").split()

    unique_visitors = set(visitors_day1) | set(visitors_day2)

    print("Day 1 visitors:", visitors_day1)
    print("Day 2 visitors:", visitors_day2)
    print("Unique visitors:", unique_visitors)
    print("Total number of unique visitors:", len(unique_visitors))


def q4():
    # Challenge 4: Course Enrollment
    # Given two sets of student IDs, find students enrolled in both courses
    course_a = {"S101", "S102", "S103", "S104"}
    course_b = {"S103", "S104", "S105", "S106"}

    students_in_both = course_a & course_b

    print("Course A students:", course_a)
    print("Course B students:", course_b)
    print("Students enrolled in both courses:", students_in_both)


def q5():
    # Challenge 5: Exclusive Enrollment
    # Find students enrolled in only one of two courses
    course_a = {"S101", "S102", "S103", "S104"}
    course_b = {"S103", "S104", "S105", "S106"}

    exclusive_students = course_a ^ course_b

    print("Course A students:", course_a)
    print("Course B students:", course_b)
    print("Students enrolled in only one course:", exclusive_students)


def q6():
    # Challenge 6: Vowel Collector
    # Given a word, find the unique vowels present in it
    word = input("Enter a word: ").lower()

    vowels = "aeiou"
    unique_vowels = set()

    for letter in word:
        if letter in vowels:
            unique_vowels.add(letter)

    print("Word:", word)
    print("Unique vowels:", unique_vowels)


def q7():
    # Challenge 7: Duplicate Counter
    # Count duplicate occurrences:
    # This program counts repeats beyond the first occurrence.
    values = input("Enter values separated by spaces: ").split()

    seen = set()
    duplicate_count = 0

    for value in values:
        if value in seen:
            duplicate_count += 1
        else:
            seen.add(value)

    print("Original list:", values)
    print("Unique values:", seen)
    print("Number of repeated occurrences beyond the first occurrence:", duplicate_count)


def q8():
    # Challenge 8: Tuple Records
    # Store student records as tuples and display details using unpacking
    students = [
        ("S101", "Amit", 85),
        ("S102", "Priya", 92),
        ("S103", "Rahul", 78)
    ]

    print("Student Records:")

    for student_id, name, marks in students:
        print("ID:", student_id)
        print("Name:", name)
        print("Marks:", marks)
        print()


def q9():
    # Challenge 9: Permission Groups
    # Use frozensets to represent fixed permission groups and use them as dictionary keys
    read_permissions = frozenset(["read"])
    write_permissions = frozenset(["read", "write"])
    admin_permissions = frozenset(["read", "write", "delete"])

    permission_groups = {
        read_permissions: "Basic User",
        write_permissions: "Editor",
        admin_permissions: "Administrator"
    }

    user_permissions = frozenset(["read", "write"])

    if user_permissions in permission_groups:
        print("Permission group:", permission_groups[user_permissions])
    else:
        print("No matching permission group found.")

    print("\nPermission groups:")
    for permissions, role in permission_groups.items():
        print(permissions, "->", role)


def q10():
    # Challenge 10: List vs Set Comparison
    # Remove duplicates while preserving order, then compare the result with list(set(values))
    values = input("Enter values separated by spaces: ").split()

    # Method 1: Remove duplicates while preserving original order
    ordered_unique_values = []

    for value in values:
        if value not in ordered_unique_values:
            ordered_unique_values.append(value)

    # Method 2: Convert to set and back to list
    set_unique_values = list(set(values))

    print("Original list:", values)
    print("Duplicates removed while preserving order:", ordered_unique_values)
    print("Result using list(set(values)):", set_unique_values)
    print("Note: list(set(values)) may not preserve the original order.")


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
        print("\n===== PYTHON SET MINI CHALLENGES =====")
        print("1. Remove Duplicates")
        print("2. Common Elements")
        print("3. Unique Visitors")
        print("4. Course Enrollment")
        print("5. Exclusive Enrollment")
        print("6. Vowel Collector")
        print("7. Duplicate Counter")
        print("8. Tuple Records")
        print("9. Permission Groups")
        print("10. List vs Set Comparison")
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