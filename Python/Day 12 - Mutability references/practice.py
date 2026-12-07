"""
Python Practice: Mutable/Immutable Objects, References, Aliasing,
Shallow Copy, Deep Copy, Equality, and Identity.

"""

import copy


# =============================
# A. Mutable and immutable objects
# =============================

def question_1_integer_reassignment():
    """1. Integer variable assignment and reassignment."""
    print("\n1. Integer variable assignment and reassignment")

    a = 10
    b = a

    print("Before reassignment:")
    print("a =", a, "| b =", b)
    print("a is b:", a is b)

    a = 20

    print("After reassignment:")
    print("a =", a, "| b =", b)
    print("a is b:", a is b)


def question_2_list_aliasing():
    """2. List assignment creates an alias, not a copy."""
    print("\n2. List assignment creates an alias, not a copy")

    original = [1, 2, 3]
    another = original

    another.append(4)

    print("original =", original)
    print("another  =", another)
    print("original is another:", original is another)


def question_3_string_immutable():
    """3. Strings cannot be modified by index assignment."""
    print("\n3. Strings cannot be modified by index assignment")

    text = "hello"
    print("Original string:", text)

    try:
        text[0] = "H"
    except TypeError as error:
        print("Error while trying text[0] = 'H':", error)

    print("String remains unchanged:", text)


def question_4_list_mutable():
    """4. Lists can be modified by index assignment."""
    print("\n4. Lists can be modified by index assignment")

    numbers = [10, 20, 30]
    print("Before modification:", numbers)

    numbers[1] = 99

    print("After modification:", numbers)


def question_5_tuple_with_nested_list():
    """5. A tuple is immutable, but its nested list can change."""
    print("\n5. A tuple is immutable, but its nested list can change")

    my_tuple = (1, 2, [3, 4])
    print("Original tuple:", my_tuple)

    my_tuple[2].append(5)

    print("After modifying nested list:", my_tuple)

    try:
        my_tuple[0] = 100
    except TypeError as error:
        print("Error while trying my_tuple[0] = 100:", error)


def question_6_dictionary_update():
    """6. Update dictionary values without creating a new dictionary."""
    print("\n6. Update dictionary values without creating a new dictionary")

    student = {"name": "Alice", "marks": 85}
    print("Before update:", student)

    student["marks"] = 95
    student["grade"] = "A"

    print("After update:", student)
    print("Same dictionary object:", id(student))


def question_7_change_object_vs_rebind():
    """7. Difference between changing an object and rebinding a variable."""
    print("\n7. Difference between changing an object and rebinding a variable")

    x = [1, 2, 3]
    y = x

    print("Before mutation:")
    print("x =", x, "| y =", y)
    print("x is y:", x is y)

    # Mutation: changes the same list object
    x.append(4)
    print("\nAfter mutation x.append(4):")
    print("x =", x, "| y =", y)
    print("x is y:", x is y)

    # Rebinding: x now refers to a new list object
    x = [10, 20, 30]
    print("\nAfter rebinding x = [10, 20, 30]:")
    print("x =", x, "| y =", y)
    print("x is y:", x is y)


def question_8_mutability_of_types():
    """8. Identify mutable and immutable built-in types."""
    print("\n8. Mutable and immutable built-in types")

    types_info = {
        "int": "Immutable",
        "float": "Immutable",
        "str": "Immutable",
        "tuple": "Immutable",
        "list": "Mutable",
        "dict": "Mutable",
        "set": "Mutable",
        "frozenset": "Immutable",
    }

    for data_type, mutability in types_info.items():
        print(f"{data_type:10} -> {mutability}")


# =============================
# B. References and aliasing
# =============================

def question_9_list_alias_proof():
    """9. Two variables referring to the same list are aliases."""
    print("\n9. Two variables referring to the same list are aliases")

    list_a = [1, 2, 3]
    list_b = list_a

    print("list_a =", list_a)
    print("list_b =", list_b)
    print("list_a is list_b:", list_a is list_b)
    print("id(list_a):", id(list_a))
    print("id(list_b):", id(list_b))


def question_10_modify_through_alias():
    """10. Modify a list through one alias and display it through the other."""
    print("\n10. Modify a list through one alias and display it through the other")

    first = ["apple", "banana"]
    second = first

    second.append("cherry")

    print("first =", first)
    print("second =", second)
    print("first is second:", first is second)


def question_11_three_dictionary_aliases():
    """11. Three variables referring to one dictionary."""
    print("\n11. Three variables referring to one dictionary")

    dict_a = {"name": "John", "age": 25}
    dict_b = dict_a
    dict_c = dict_a

    dict_b["age"] = 26

    print("dict_a =", dict_a)
    print("dict_b =", dict_b)
    print("dict_c =", dict_c)
    print("dict_a is dict_b:", dict_a is dict_b)
    print("dict_a is dict_c:", dict_a is dict_c)


def question_12_nested_list_aliasing():
    """12. Nested list aliasing and modification of inner list."""
    print("\n12. Nested list aliasing and modification of inner list")

    nested = [[1, 2], [3, 4]]
    another = nested

    another[0].append(99)

    print("nested  =", nested)
    print("another =", another)
    print("nested is another:", nested is another)


def question_13_function_mutates_list():
    """13. Function receives a list and appends an item to it."""
    print("\n13. Function receives a list and appends an item to it")

    def append_item(items):
        items.append("new item")

    my_list = [1, 2, 3]
    print("Before function call:", my_list)

    append_item(my_list)

    print("After function call:", my_list)


def question_14_function_rebinds_list():
    """14. Function reassigns its local list parameter to a new list."""
    print("\n14. Function reassigns its local list parameter to a new list")

    def reassign_list(items):
        print("Inside function, before rebinding:", items)
        items = [100, 200, 300]
        print("Inside function, after rebinding:", items)

    my_list = [1, 2, 3]
    print("Before function call:", my_list)

    reassign_list(my_list)

    print("After function call:", my_list)


def question_15_mutation_vs_rebinding():
    """15. Compare mutation and rebinding inside functions."""
    print("\n15. Compare mutation and rebinding inside functions")

    def mutate_list(items):
        items.append("mutated")

    def rebind_list(items):
        items = ["rebound"]

    original = [1, 2, 3]

    mutate_list(original)
    print("After mutation:", original)

    rebind_list(original)
    print("After rebinding:", original)


def question_16_id_of_aliases_and_copies():
    """16. Use id() to compare aliased and independently created lists."""
    print("\n16. Use id() to compare aliased and independently created lists")

    list_a = [1, 2, 3]
    list_b = list_a
    list_c = [1, 2, 3]

    print("id(list_a):", id(list_a))
    print("id(list_b):", id(list_b))
    print("id(list_c):", id(list_c))

    print("list_a is list_b:", list_a is list_b)
    print("list_a is list_c:", list_a is list_c)
    print("list_a == list_c:", list_a == list_c)


# =============================
# C. Shallow copying
# =============================

def question_17_shallow_copy_using_copy_method():
    """17. Shallow copy of a flat list using list.copy()."""
    print("\n17. Shallow copy of a flat list using list.copy()")

    original = [1, 2, 3]
    shallow = original.copy()

    print("original =", original)
    print("shallow  =", shallow)
    print("original is shallow:", original is shallow)
    print("original == shallow:", original == shallow)


def question_18_shallow_copy_using_slicing():
    """18. Shallow copy of a list using slicing."""
    print("\n18. Shallow copy of a list using slicing")

    original = [10, 20, 30]
    shallow = original[:]

    print("original =", original)
    print("shallow  =", shallow)
    print("original is shallow:", original is shallow)


def question_19_shallow_copy_using_list_constructor():
    """19. Shallow copy using list()."""
    print("\n19. Shallow copy using list()")

    original = [5, 10, 15]
    shallow = list(original)

    print("original =", original)
    print("shallow  =", shallow)
    print("original is shallow:", original is shallow)


def question_20_shallow_copy_using_copy_copy():
    """20. Shallow copy using copy.copy()."""
    print("\n20. Shallow copy using copy.copy()")

    original = [7, 14, 21]
    shallow = copy.copy(original)

    print("original =", original)
    print("shallow  =", shallow)
    print("original is shallow:", original is shallow)


def question_21_shallow_copy_outer_objects_differ():
    """21. Original list and shallow copy are different outer objects."""
    print("\n21. Original list and shallow copy are different outer objects")

    original = [1, 2, 3]
    shallow = original.copy()

    print("id(original):", id(original))
    print("id(shallow):", id(shallow))
    print("original is shallow:", original is shallow)


def question_22_modify_outer_shallow_copy():
    """22. Modify outer structure of shallow copy and observe original."""
    print("\n22. Modify outer structure of shallow copy and observe original")

    original = [1, 2, 3]
    shallow = original.copy()

    shallow.append(4)

    print("original =", original)
    print("shallow  =", shallow)


def question_23_nested_list_shallow_copy_identities():
    """23. Compare identities of inner lists in a shallow copy."""
    print("\n23. Compare identities of inner lists in a shallow copy")

    original = [[1, 2], [3, 4]]
    shallow = original.copy()

    print("id(original[0]):", id(original[0]))
    print("id(shallow[0]):", id(shallow[0]))
    print("original[0] is shallow[0]:", original[0] is shallow[0])

    print("id(original[1]):", id(original[1]))
    print("id(shallow[1]):", id(shallow[1]))
    print("original[1] is shallow[1]:", original[1] is shallow[1])


def question_24_modify_nested_list_through_shallow_copy():
    """24. Modify a nested list through shallow copy and observe original."""
    print("\n24. Modify a nested list through shallow copy and observe original")

    original = [[1, 2], [3, 4]]
    shallow = original.copy()

    shallow[0].append(99)

    print("original =", original)
    print("shallow  =", shallow)


def question_25_replace_inner_list_reference():
    """25. Replace an inner-list reference in the shallow copy."""
    print("\n25. Replace an inner-list reference in the shallow copy")

    original = [[1, 2], [3, 4]]
    shallow = original.copy()

    shallow[0] = [100, 200]

    print("original =", original)
    print("shallow  =", shallow)
    print("Replacing an inner list affects only the shallow copy.")


def question_26_shallow_copy_dictionary_nested_list():
    """26. Shallow copy of dictionary containing a nested list."""
    print("\n26. Shallow copy of dictionary containing a nested list")

    original = {"name": "Alice", "scores": [80, 90]}
    shallow = original.copy()

    shallow["scores"].append(100)

    print("original =", original)
    print("shallow  =", shallow)
    print("Nested list is shared between original and shallow copy.")


# =============================
# D. Deep copying
# =============================

def question_27_deep_copy_nested_list():
    """27. Deep copy of a nested list using copy.deepcopy()."""
    print("\n27. Deep copy of a nested list using copy.deepcopy()")

    original = [[1, 2], [3, 4]]
    deep = copy.deepcopy(original)

    print("original =", original)
    print("deep     =", deep)
    print("original is deep:", original is deep)


def question_28_deep_copy_outer_identities():
    """28. Compare identities of original and deep-copied outer lists."""
    print("\n28. Compare identities of original and deep-copied outer lists")

    original = [[1, 2], [3, 4]]
    deep = copy.deepcopy(original)

    print("id(original):", id(original))
    print("id(deep):", id(deep))
    print("original is deep:", original is deep)


def question_29_deep_copy_inner_identities():
    """29. Compare identities of corresponding inner lists."""
    print("\n29. Compare identities of corresponding inner lists")

    original = [[1, 2], [3, 4]]
    deep = copy.deepcopy(original)

    print("original[0] is deep[0]:", original[0] is deep[0])
    print("original[1] is deep[1]:", original[1] is deep[1])

    print("id(original[0]):", id(original[0]))
    print("id(deep[0]):", id(deep[0]))


def question_30_modify_deep_copy_nested_list():
    """30. Modify nested list in deep copy and verify original unchanged."""
    print("\n30. Modify nested list in deep copy and verify original unchanged")

    original = [[1, 2], [3, 4]]
    deep = copy.deepcopy(original)

    deep[0].append(99)

    print("original =", original)
    print("deep     =", deep)


def question_31_deep_copy_nested_dictionary():
    """31. Deep copy of nested dictionary containing lists and dictionaries."""
    print("\n31. Deep copy of nested dictionary containing lists and dictionaries")

    original = {
        "student": "Alice",
        "subjects": ["Math", "Science"],
        "marks": {"Math": 90, "Science": 85},
    }

    deep = copy.deepcopy(original)

    print("original =", original)
    print("deep     =", deep)
    print("original is deep:", original is deep)


def question_32_modify_multiple_nested_values():
    """32. Modify multiple nested values in deep copy and compare original."""
    print("\n32. Modify multiple nested values in deep copy and compare original")

    original = {
        "student": "Alice",
        "subjects": ["Math", "Science"],
        "marks": {"Math": 90, "Science": 85},
    }

    deep = copy.deepcopy(original)

    deep["student"] = "Bob"
    deep["subjects"].append("English")
    deep["marks"]["Math"] = 95

    print("original =", original)
    print("deep     =", deep)


def question_33_shallow_vs_deep_nested_lists():
    """33. Compare shallow-copy and deep-copy behavior for nested lists."""
    print("\n33. Compare shallow-copy and deep-copy behavior for nested lists")

    original = [[1, 2], [3, 4]]

    shallow = original.copy()
    deep = copy.deepcopy(original)

    shallow[0].append(99)
    deep[1].append(88)

    print("original =", original)
    print("shallow  =", shallow)
    print("deep     =", deep)


def question_34_deep_copy_three_levels():
    """34. Nested collection with at least three levels and deep-copy independence."""
    print("\n34. Nested collection with at least three levels and deep-copy independence")

    original = {
        "level1": {
            "level2": {
                "level3": [1, 2, 3]
            }
        }
    }

    deep = copy.deepcopy(original)

    deep["level1"]["level2"]["level3"].append(4)

    print("original =", original)
    print("deep     =", deep)


# =============================
# E. Equality and identity
# =============================

def question_35_separate_equal_lists():
    """35. Two separate lists with equal values: == and is."""
    print("\n35. Two separate lists with equal values: == and is")

    list_a = [1, 2, 3]
    list_b = [1, 2, 3]

    print("list_a =", list_a)
    print("list_b =", list_b)
    print("list_a == list_b:", list_a == list_b)
    print("list_a is list_b:", list_a is list_b)


def question_36_assigned_list_comparison():
    """36. Assign one list to another and compare == and is."""
    print("\n36. Assign one list to another and compare == and is")

    list_a = [1, 2, 3]
    list_b = list_a

    print("list_a =", list_a)
    print("list_b =", list_b)
    print("list_a == list_b:", list_a == list_b)
    print("list_a is list_b:", list_a is list_b)


def question_37_shallow_copy_comparison():
    """37. Compare shallow copy and original using == and is."""
    print("\n37. Compare shallow copy and original using == and is")

    original = [1, 2, 3]
    shallow = original.copy()

    print("original == shallow:", original == shallow)
    print("original is shallow:", original is shallow)


def question_38_deep_copy_comparison():
    """38. Compare deep copy and original using == and is."""
    print("\n38. Compare deep copy and original using == and is")

    original = [1, 2, 3]
    deep = copy.deepcopy(original)

    print("original == deep:", original == deep)
    print("original is deep:", original is deep)


def question_39_is_none_check():
    """39. Use is None to check whether a variable contains None."""
    print("\n39. Use is None to check whether a variable contains None")

    value = None

    if value is None:
        print("value is None")
    else:
        print("value is not None")

    value = 10

    if value is None:
        print("value is None")
    else:
        print("value is not None")


def question_40_equal_dictionaries():
    """40. Two separate dictionaries with equal key-value pairs."""
    print("\n40. Two separate dictionaries with equal key-value pairs")

    dict_a = {"name": "Alice", "age": 25}
    dict_b = {"name": "Alice", "age": 25}

    print("dict_a =", dict_a)
    print("dict_b =", dict_b)
    print("dict_a == dict_b:", dict_a == dict_b)
    print("dict_a is dict_b:", dict_a is dict_b)


def question_41_do_not_use_is_for_values():
    """41. Why is should not be used for ordinary string or numeric comparisons."""
    print("\n41. Why is should not be used for ordinary string or numeric comparisons")

    a = 1000
    b = 1000

    print("a == b:", a == b)
    print("a is b:", a is b)

    string_a = "hello world"
    string_b = "hello world"

    print("string_a == string_b:", string_a == string_b)
    print("string_a is string_b:", string_a is string_b)

    print("Use == for value comparison and is only for identity checks.")


def question_42_id_before_and_after_modification():
    """42. Use id() to observe identity of a list before and after modification."""
    print("\n42. Use id() to observe identity of a list before and after modification")

    my_list = [1, 2, 3]

    print("Before modification:")
    print("my_list =", my_list)
    print("id(my_list):", id(my_list))

    my_list.append(4)

    print("After modification:")
    print("my_list =", my_list)
    print("id(my_list):", id(my_list))

    print("The id remains the same because the same list object was modified.")


def main():
    """Run all question functions."""
    questions = [
        question_1_integer_reassignment,
        question_2_list_aliasing,
        question_3_string_immutable,
        question_4_list_mutable,
        question_5_tuple_with_nested_list,
        question_6_dictionary_update,
        question_7_change_object_vs_rebind,
        question_8_mutability_of_types,
        question_9_list_alias_proof,
        question_10_modify_through_alias,
        question_11_three_dictionary_aliases,
        question_12_nested_list_aliasing,
        question_13_function_mutates_list,
        question_14_function_rebinds_list,
        question_15_mutation_vs_rebinding,
        question_16_id_of_aliases_and_copies,
        question_17_shallow_copy_using_copy_method,
        question_18_shallow_copy_using_slicing,
        question_19_shallow_copy_using_list_constructor,
        question_20_shallow_copy_using_copy_copy,
        question_21_shallow_copy_outer_objects_differ,
        question_22_modify_outer_shallow_copy,
        question_23_nested_list_shallow_copy_identities,
        question_24_modify_nested_list_through_shallow_copy,
        question_25_replace_inner_list_reference,
        question_26_shallow_copy_dictionary_nested_list,
        question_27_deep_copy_nested_list,
        question_28_deep_copy_outer_identities,
        question_29_deep_copy_inner_identities,
        question_30_modify_deep_copy_nested_list,
        question_31_deep_copy_nested_dictionary,
        question_32_modify_multiple_nested_values,
        question_33_shallow_vs_deep_nested_lists,
        question_34_deep_copy_three_levels,
        question_35_separate_equal_lists,
        question_36_assigned_list_comparison,
        question_37_shallow_copy_comparison,
        question_38_deep_copy_comparison,
        question_39_is_none_check,
        question_40_equal_dictionaries,
        question_41_do_not_use_is_for_values,
        question_42_id_before_and_after_modification,
    ]

    for question_function in questions:
        question_function()


if __name__ == "__main__":
    main()