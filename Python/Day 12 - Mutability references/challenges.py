"""
Python Challenges: Assignment, Shallow Copy, Deep Copy,
References, and Nested Data Structures.

Each challenge is implemented in its own function.
Run: python challenges.py
"""

import copy


# =========================================================
# Challenge 1: Nested student marks with assignment,
# shallow copy, and deep copy
# =========================================================

def challenge1():
    print("\nChallenge 1: Nested student marks with assignment, shallow copy, and deep copy")

    student_marks = [
        ["Alice", [80, 85, 90]],
        ["Bob", [70, 75, 80]],
        ["Charlie", [88, 92, 79]],
    ]

    # Assignment creates an alias, not a copy
    assigned = student_marks

    # Shallow copy creates a new outer list but shares inner lists
    shallow = student_marks.copy()

    # Deep copy creates new outer and inner lists
    deep = copy.deepcopy(student_marks)

    print("Original:", student_marks)
    print("Assigned:", assigned)
    print("Shallow :", shallow)
    print("Deep    :", deep)

    # Modify through assignment
    assigned[0][1].append(100)

    print("\nAfter assigned[0][1].append(100):")
    print("Original:", student_marks)
    print("Assigned:", assigned)
    print("Shallow :", shallow)
    print("Deep    :", deep)

    # Modify through shallow copy
    shallow[1][1].append(95)

    print("\nAfter shallow[1][1].append(95):")
    print("Original:", student_marks)
    print("Shallow :", shallow)
    print("Deep    :", deep)

    # Modify through deep copy
    deep[2][1].append(99)

    print("\nAfter deep[2][1].append(99):")
    print("Original:", student_marks)
    print("Shallow :", shallow)
    print("Deep    :", deep)


# =========================================================
# Challenge 2: Student dictionary with nested list
# and nested dictionary
# =========================================================

def challenge2():
    print("\nChallenge 2: Student dictionary with nested list and nested dictionary")

    student = {
        "name": "Alice",
        "marks": [80, 85, 90],
        "personal_details": {
            "age": 20,
            "city": "Mumbai",
            "email": "alice@example.com",
        },
    }

    shallow = student.copy()
    deep = copy.deepcopy(student)

    print("Original:", student)
    print("Shallow :", shallow)
    print("Deep    :", deep)

    # Modify nested list through shallow copy
    shallow["marks"].append(95)

    print("\nAfter shallow['marks'].append(95):")
    print("Original:", student)
    print("Shallow :", shallow)
    print("Deep    :", deep)

    # Modify nested dictionary through deep copy
    deep["personal_details"]["city"] = "Delhi"
    deep["personal_details"]["age"] = 21

    print("\nAfter modifying deep copy:")
    print("Original:", student)
    print("Shallow :", shallow)
    print("Deep    :", deep)


# =========================================================
# Challenge 3: Function updates nested value in
# a list of dictionaries
# =========================================================

def challenge3():
    print("\nChallenge 3: Function updates one nested value in a list of dictionaries")

    def update_marks(students, student_name, new_marks):
        for student in students:
            if student["name"] == student_name:
                student["marks"] = new_marks
                break

    students = [
        {"name": "Alice", "marks": [80, 85]},
        {"name": "Bob", "marks": [70, 75]},
        {"name": "Charlie", "marks": [88, 92]},
    ]

    print("Before function call:")
    print(students)

    update_marks(students, "Bob", [90, 95])

    print("\nAfter function call:")
    print(students)

    print("\nThe caller's data changed because the function received a reference")
    print("to the same list of dictionaries and modified one of its elements.")


# =========================================================
# Challenge 4: Function returns a deep copy so the caller
# can modify it independently
# =========================================================

def challenge4():
    print("\nChallenge 4: Function returns a deep copy of a nested list")

    def get_independent_copy(nested_list):
        return copy.deepcopy(nested_list)

    original = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]

    independent = get_independent_copy(original)

    print("Original before modification:", original)
    print("Independent copy before modification:", independent)

    independent[0].append(100)
    independent[1][0] = 400

    print("\nAfter modifying independent copy:")
    print("Original:", original)
    print("Independent copy:", independent)

    print("\nThe original remains unchanged because deepcopy created separate")
    print("copies of both the outer and inner lists.")


# =========================================================
# Challenge 5: Nested list containing mutable and
# immutable values
# =========================================================

def challenge5():
    print("\nChallenge 5: Nested list containing mutable and immutable values")

    data = [
        10,                 # Immutable integer
        "hello",            # Immutable string
        (1, 2),             # Immutable tuple
        [20, 30],           # Mutable list
        {"key": "value"},   # Mutable dictionary
    ]

    print("Original data:", data)

    # Replacing an immutable value at the outer-list level is allowed
    data[0] = 99
    print("\nAfter data[0] = 99:")
    print("data =", data)
    print("This replaced the reference at index 0; it did not change the old integer.")

    # Strings are immutable
    try:
        data[1][0] = "H"
    except TypeError as error:
        print("\nStrings cannot be changed by index:", error)

    # Tuples are immutable
    try:
        data[2][0] = 100
    except TypeError as error:
        print("Tuples cannot be changed by index:", error)

    # Lists and dictionaries are mutable
    data[3].append(40)
    data[4]["key"] = "updated value"

    print("\nAfter modifying mutable nested objects:")
    print("data =", data)


# =========================================================
# Challenge 6: Assignment does not create a copy
# =========================================================

def challenge6():
    print("\nChallenge 6: Experiment proves assignment does not create a copy")

    original = [1, 2, 3]
    assigned = original

    print("original id:", id(original))
    print("assigned id:", id(assigned))

    print("original is assigned:", original is assigned)

    assigned.append(4)

    print("\nAfter assigned.append(4):")
    print("original =", original)
    print("assigned =", assigned)
    print("original is assigned:", original is assigned)

    print("\nBoth variables changed because they refer to the same list object.")
    print("Assignment does not create a new copy.")


# =========================================================
# Challenge 7: Identity relationships among original,
# alias, shallow copy, and deep copy
# =========================================================

def challenge7():
    print("\nChallenge 7: Identity relationships among original, alias, shallow copy, and deep copy")

    original = [[1, 2], [3, 4]]

    alias = original
    shallow = original.copy()
    deep = copy.deepcopy(original)

    print("Object identity comparison:")
    print("original is alias:  ", original is alias)
    print("original is shallow:", original is shallow)
    print("original is deep:   ", original is deep)

    print("\nInner-list identity comparison:")
    print("original[0] is alias[0]:  ", original[0] is alias[0])
    print("original[0] is shallow[0]:", original[0] is shallow[0])
    print("original[0] is deep[0]:   ", original[0] is deep[0])

    print("\nid values:")
    print("id(original):", id(original))
    print("id(alias):   ", id(alias))
    print("id(shallow): ", id(shallow))
    print("id(deep):    ", id(deep))

    print("\nExplanation:")
    print("- alias refers to the exact same object as original.")
    print("- shallow is a new outer list, but its inner lists are shared.")
    print("- deep is a new outer list with independently copied inner lists.")


# =========================================================
# Challenge 8: When to choose assignment, shallow copy,
# or deep copy
# =========================================================

def challenge8():
    print("\nChallenge 8: When to choose assignment, shallow copy, or deep copy")

    # ASSIGNMENT
    # Use assignment when two variables should refer to the same object.
    original = [1, 2, 3]
    alias = original

    print("Assignment example:")
    print("original =", original)
    print("alias =", alias)
    print("original is alias:", original is alias)

    # SHALLOW COPY
    # Use a shallow copy when the outer container must be independent,
    # but sharing nested objects is acceptable.
    shallow = original.copy()

    print("\nShallow copy example:")
    print("original =", original)
    print("shallow =", shallow)
    print("original is shallow:", original is shallow)

    # DEEP COPY
    # Use a deep copy when nested mutable data must also be independent.
    nested_original = [[1, 2], [3, 4]]
    deep = copy.deepcopy(nested_original)

    print("\nDeep copy example:")
    print("nested_original =", nested_original)
    print("deep =", deep)
    print("nested_original is deep:", nested_original is deep)
    print("nested_original[0] is deep[0]:", nested_original[0] is deep[0])

    # Explanation:
    #
    # 1. Use ASSIGNMENT when two variables should refer to the same object.
    #    Example: passing the same list to another part of a program.
    #
    # 2. Use SHALLOW COPY when you need a new outer list or dictionary,
    #    but it is safe for nested objects to remain shared.
    #    Example: creating a new list of items while retaining shared
    #    product objects or configuration dictionaries.
    #
    # 3. Use DEEP COPY when you need a fully independent copy of nested
    #    mutable data.
    #    Example: copying a student record containing nested marks and
    #    personal details, then changing the copy without affecting the
    #    original record.


def main():
    """Run all challenge functions."""
    challenges = [
        challenge1,
        challenge2,
        challenge3,
        challenge4,
        challenge5,
        challenge6,
        challenge7,
        challenge8,
    ]

    for challenge in challenges:
        challenge()


if __name__ == "__main__":
    main()