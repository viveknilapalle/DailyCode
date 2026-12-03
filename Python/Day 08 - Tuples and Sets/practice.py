def q1():
    # Create a tuple containing five integers and print it
    numbers = (10, 20, 30, 40, 50)
    print("Tuple of integers:", numbers)


def q2():
    # Create a tuple containing a string, integer, float and boolean
    mixed = ("Python", 25, 3.14, True)
    print("Mixed-type tuple:", mixed)


def q3():
    # Create an empty tuple using two different approaches
    empty_tuple1 = ()
    empty_tuple2 = tuple()

    print("Empty tuple using ():", empty_tuple1)
    print("Empty tuple using tuple():", empty_tuple2)
    print("Type of empty_tuple1:", type(empty_tuple1))
    print("Type of empty_tuple2:", type(empty_tuple2))


def q4():
    # Create a single-element tuple and verify its type
    single_element = (10,)

    print("Single-element tuple:", single_element)
    print("Type:", type(single_element))


def q5():
    # Convert a list into a tuple
    my_list = [1, 2, 3, 4, 5]
    my_tuple = tuple(my_list)

    print("Original list:", my_list)
    print("Converted tuple:", my_tuple)
    print("Type:", type(my_tuple))


def q6():
    # Access the first, third and last elements of a tuple
    fruits = ("apple", "banana", "mango", "orange", "grape")

    print("First element:", fruits[0])
    print("Third element:", fruits[2])
    print("Last element:", fruits[-1])


def q7():
    # Print a tuple using negative indexing
    fruits = ("apple", "banana", "mango", "orange", "grape")

    print("Last element:", fruits[-1])
    print("Second-last element:", fruits[-2])
    print("Third-last element:", fruits[-3])


def q8():
    # Extract the first three elements using slicing
    numbers = (10, 20, 30, 40, 50, 60)
    first_three = numbers[:3]

    print("Original tuple:", numbers)
    print("First three elements:", first_three)


def q9():
    # Reverse a tuple using slicing
    numbers = (1, 2, 3, 4, 5)
    reversed_tuple = numbers[::-1]

    print("Original tuple:", numbers)
    print("Reversed tuple:", reversed_tuple)


def q10():
    # Find the length of a tuple using len()
    numbers = (10, 20, 30, 40, 50)
    print("Tuple:", numbers)
    print("Length of tuple:", len(numbers))

def q11():
    # Pack three values into a tuple and print the result
    name = "Amit"
    age = 25
    city = "Hyderabad"

    person = (name, age, city)

    print("Packed tuple:", person)


def q12():
    # Unpack a tuple into separate variables
    person = ("Amit", 25, "Hyderabad")

    name, age, city = person

    print("Name:", name)
    print("Age:", age)
    print("City:", city)


def q13():
    # Swap two variables using tuple unpacking
    a = 10
    b = 20

    print("Before swapping:")
    print("a =", a)
    print("b =", b)

    a, b = b, a

    print("After swapping:")
    print("a =", a)
    print("b =", b)


def q14():
    # Use starred unpacking to collect middle elements into a list
    numbers = (1, 2, 3, 4, 5, 6, 7)

    first, *middle, last = numbers

    print("First element:", first)
    print("Middle elements:", middle)
    print("Last element:", last)


def q15():
    # Use count() to count occurrences of a value
    numbers = (1, 2, 2, 3, 2, 4, 5)
    value = 2

    print("Tuple:", numbers)
    print(f"Count of {value}:", numbers.count(value))


def q16():
    # Use index() to find the first occurrence of a value
    fruits = ("apple", "banana", "mango", "orange")
    value = "mango"

    print("Tuple:", fruits)
    print(f"Index of {value}:", fruits.index(value))


def q17():
    # Check whether a value exists before calling index()
    fruits = ("apple", "banana", "mango", "orange")
    value = input("Enter a fruit to search: ")

    if value in fruits:
        index = fruits.index(value)
        print(f"{value} is found at index {index}.")
    else:
        print(f"{value} is not present in the tuple.")


def q18():
    # Iterate through a tuple using a for loop
    fruits = ("apple", "banana", "mango", "orange")

    print("Tuple elements:")
    for fruit in fruits:
        print(fruit)


def q19():
    # Create a list of student records as tuples and unpack each record in a loop
    students = [
        ("Amit", 85, 90),
        ("Priya", 92, 88),
        ("Rahul", 70, 75)
    ]

    print("Student records:")

    for name, marks1, marks2 in students:
        print("Name:", name)
        print("Marks 1:", marks1)
        print("Marks 2:", marks2)
        print()


def q20():
    # Create a new tuple by combining two existing tuples
    tuple1 = (1, 2, 3)
    tuple2 = (4, 5, 6)

    combined_tuple = tuple1 + tuple2

    print("Tuple 1:", tuple1)
    print("Tuple 2:", tuple2)
    print("Combined tuple:", combined_tuple)

def q21():
    # Create a set containing duplicate values and observe the result
    numbers = {1, 2, 2, 3, 3, 3, 4}

    print("Set with duplicate values:", numbers)
    print("Duplicates are automatically removed in a set.")


def q22():
    # Create an empty set and verify its type
    empty_set = set()

    print("Empty set:", empty_set)
    print("Type:", type(empty_set))


def q23():
    # Convert a list with duplicates into a set
    numbers = [1, 2, 2, 3, 3, 3, 4, 4]
    unique_numbers = set(numbers)

    print("Original list:", numbers)
    print("Set after removing duplicates:", unique_numbers)


def q24():
    # Add one element using add()
    fruits = {"apple", "banana"}
    fruits.add("mango")

    print("Set after add():", fruits)


def q25():
    # Add multiple elements using update()
    fruits = {"apple", "banana"}
    fruits.update(["mango", "orange", "grape"])

    print("Set after update():", fruits)


def q26():
    # Remove an element using remove()
    fruits = {"apple", "banana", "mango"}
    value = input("Enter a fruit to remove: ")

    if value in fruits:
        fruits.remove(value)
        print("Set after remove():", fruits)
    else:
        print("Value not found in the set.")


def q27():
    # Use discard() with a value that does not exist
    fruits = {"apple", "banana", "mango"}
    fruits.discard("grape")

    print("Set after discard():", fruits)
    print("discard() does not raise an error if the value is not present.")


def q28():
    # Use pop() and display the removed element
    fruits = {"apple", "banana", "mango"}
    removed_element = fruits.pop()

    print("Removed element:", removed_element)
    print("Set after pop():", fruits)


def q29():
    # Check whether an element exists using 'in'
    fruits = {"apple", "banana", "mango"}
    value = input("Enter a fruit to search: ")

    if value in fruits:
        print(f"{value} exists in the set.")
    else:
        print(f"{value} does not exist in the set.")


def q30():
    # Find the number of unique elements in a list using a set and len()
    numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
    unique_numbers = set(numbers)

    print("Original list:", numbers)
    print("Unique elements:", unique_numbers)
    print("Number of unique elements:", len(unique_numbers))

def q31():
    # Find the union of two sets using '|'
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}

    union_set = set1 | set2

    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Union using |:", union_set)


def q32():
    # Find the intersection using '&'
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}

    intersection_set = set1 & set2

    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Intersection using &:", intersection_set)


def q33():
    # Find the difference in both directions
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}

    difference1 = set1 - set2
    difference2 = set2 - set1

    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Set 1 - Set 2:", difference1)
    print("Set 2 - Set 1:", difference2)


def q34():
    # Find the symmetric difference using '^'
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}

    symmetric_difference = set1 ^ set2

    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Symmetric difference using ^:", symmetric_difference)


def q35():
    # Repeat the four operations using their methods
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}

    print("Set 1:", set1)
    print("Set 2:", set2)

    print("Union using union():", set1.union(set2))
    print("Intersection using intersection():", set1.intersection(set2))
    print("Difference using difference():", set1.difference(set2))
    print("Symmetric difference using symmetric_difference():", set1.symmetric_difference(set2))


def q36():
    # Check whether one set is a subset of another
    set1 = {1, 2, 3}
    set2 = {1, 2, 3, 4, 5}

    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Is set1 a subset of set2?", set1.issubset(set2))


def q37():
    # Check whether one set is a superset of another
    set1 = {1, 2, 3, 4, 5}
    set2 = {1, 2, 3}

    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Is set1 a superset of set2?", set1.issuperset(set2))


def q38():
    # Check whether two sets are disjoint
    set1 = {1, 2, 3}
    set2 = {4, 5, 6}

    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Are the sets disjoint?", set1.isdisjoint(set2))


def q39():
    # Update a set using intersection_update()
    set1 = {1, 2, 3, 4, 5}
    set2 = {3, 4, 5, 6, 7}

    print("Set 1 before intersection_update():", set1)
    print("Set 2:", set2)

    set1.intersection_update(set2)

    print("Set 1 after intersection_update():", set1)


def q40():
    # Use difference_update() to remove common values from a set
    set1 = {1, 2, 3, 4, 5}
    set2 = {3, 4, 5, 6, 7}

    print("Set 1 before difference_update():", set1)
    print("Set 2:", set2)

    set1.difference_update(set2)

    print("Set 1 after difference_update():", set1)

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
        print("\n===== PYTHON TUPLE AND SET PROGRAMS =====")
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