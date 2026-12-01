# string_practice.py
# Python String Practice — Questions 1 to 45


# ============================================================
# SECTION A: STRING BASICS AND INDEXING
# ============================================================

def q1():
    text = input("Enter a string: ")
    print("Length of the string:", len(text))


def q2():
    text = input("Enter a non-empty string: ")

    if len(text) == 0:
        print("The string is empty.")
        return

    print("First character:", text[0])
    print("Last character:", text[-1])


def q3():
    text = input("Enter a string: ")

    if len(text) == 0:
        print("The string is empty.")
        return

    length = len(text)

    if length % 2 == 1:
        middle = text[length // 2]
        print("Middle character:", middle)
    else:
        middle1 = text[(length // 2) - 1]
        middle2 = text[length // 2]
        print("Middle characters:", middle1 + middle2)


def q4():
    text = input("Enter a string: ")

    print("Characters using positive indexing:")

    for index in range(len(text)):
        print(f"Index {index}: {text[index]}")


def q5():
    text = input("Enter a string: ")

    if len(text) >= 3:
        print("Last three characters:", text[-3:])
    else:
        print("The string has fewer than 3 characters:", text)


def q6():
    text = input("Enter a string: ")
    length = len(text)

    first_half = text[:length // 2]
    second_half = text[length // 2:]

    print("First half:", first_half)
    print("Second half:", second_half)


def q7():
    text = input("Enter a string: ")

    if "Python" in text:
        print("The string contains 'Python'.")
    else:
        print("The string does not contain 'Python'.")


def q8():
    text = input("Enter a string: ")
    print("Every second character:", text[::2])


def q9():
    text = "Hello, World 123! @Python#"

    print("String:", text)
    print("Length:", len(text))
    print("First character:", text[0])
    print("Last character:", text[-1])
    print("Character at index 5:", text[5])
    print("Character at index 10:", text[10])


def q10():
    original = "hello"

    print("Original string:", original)

    try:
        original[0] = "H"
    except TypeError:
        print("Strings are immutable, so characters cannot be changed directly.")

    modified = "H" + original[1:]
    print("Modified copy:", modified)


# ============================================================
# SECTION B: SLICING AND REVERSING
# ============================================================

def q11():
    text = input("Enter a string: ")
    print("Reversed string using slicing:", text[::-1])


def q12():
    text = input("Enter a string: ")

    reversed_text = ""

    for character in text:
        reversed_text = character + reversed_text

    print("Reversed string using loop:", reversed_text)


def q13():
    text = input("Enter a string: ")

    start = int(input("Enter start index: "))
    stop = int(input("Enter stop index: "))

    substring = text[start:stop]
    print("Substring:", substring)


def q14():
    text = input("Enter a string: ")
    print("Backwards with every second character:", text[::-2])


def q15():
    text = input("Enter a string: ")
    length = len(text)

    first_half = text[:length // 2]
    second_half = text[length // 2:]

    if length % 2 == 1:
        second_half = second_half[1:]

    reversed_second_half = second_half[::-1]

    if first_half == reversed_second_half:
        print("The first half matches the reversed second half.")
    else:
        print("The first half does not match the reversed second half.")


# ============================================================
# SECTION C: STRING METHODS
# ============================================================

def q16():
    sentence = input("Enter a sentence: ")
    words = sentence.split()

    print("Words:", words)


def q17():
    words = input("Enter words separated by spaces: ").split()
    joined = "-".join(words)

    print("Words joined with hyphen:", joined)


def q18():
    text = input("Enter text with extra spaces: ")
    cleaned = text.strip()

    print("Before stripping:", repr(text))
    print("After stripping:", repr(cleaned))


def q19():
    sentence = input("Enter a sentence: ")
    replaced = sentence.replace(" ", "_")

    print("Spaces replaced with underscores:", replaced)


def q20():
    sentence = input("Enter a sentence: ")
    word = input("Enter the word to replace: ")
    replacement = input("Enter the replacement word: ")

    result = sentence.replace(word, replacement, 2)
    print("After replacing first two occurrences:", result)


def q21():
    sentence = input("Enter a sentence: ")
    substring = input("Enter a substring to find: ")

    position = sentence.find(substring)

    if position != -1:
        print(f"'{substring}' found at index {position}.")
    else:
        print(f"'{substring}' is not present.")


def q22():
    file_name = input("Enter a file name: ")

    if file_name.startswith("report"):
        print("The file name starts with 'report'.")
    else:
        print("The file name does not start with 'report'.")


def q23():
    file_name = input("Enter a file name: ")

    if file_name.endswith((".pdf", ".txt", ".csv")):
        print("The file has an accepted extension.")
    else:
        print("The file does not have an accepted extension.")


def q24():
    text = input("Enter a string: ")
    character = input("Enter a character to count: ")

    count = text.count(character)
    print(f"'{character}' occurs {count} time(s).")


def q25():
    sentence = input("Enter a sentence: ")

    print("Lowercase:", sentence.lower())
    print("Uppercase:", sentence.upper())
    print("Title case:", sentence.title())


# ============================================================
# SECTION D: F-STRINGS AND FORMATTING
# ============================================================

def q26():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    print(f"Hello, {name}! You are {age} years old.")


def q27():
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))

    print(f"Sum: {first + second:.2f}")
    print(f"Difference: {first - second:.2f}")
    print(f"Product: {first * second:.2f}")

    if second != 0:
        print(f"Quotient: {first / second:.2f}")
    else:
        print("Quotient: Cannot divide by zero.")


def q28():
    price = float(input("Enter a price: "))
    print(f"Price: ₹{price:.2f}")


def q29():
    number = int(input("Enter a number: "))
    print(f"Right-aligned number: {number:>10}")


def q30():
    number = int(input("Enter a large number: "))
    print(f"Number with thousands separator: {number:,}")


def q31():
    name = input("Enter student name: ")
    marks = float(input("Enter marks obtained: "))
    total_marks = float(input("Enter total maximum marks: "))

    percentage = (marks / total_marks) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    print("\nSTUDENT REPORT")
    print("-" * 30)
    print(f"Name: {name}")
    print(f"Marks: {marks:.2f}/{total_marks:.2f}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")


def q32():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    message = "My name is {} and I am {} years old.".format(name, age)
    print(message)


# ============================================================
# SECTION E: STRING PROBLEM-SOLVING
# ============================================================

def q33():
    text = input("Enter a string: ")

    vowels = "aeiouAEIOU"
    count = 0

    for character in text:
        if character in vowels:
            count += 1

    print("Number of vowels:", count)


def q34():
    text = input("Enter a string: ")

    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for character in text:
        if character.isalpha():
            if character in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    print("Vowels:", vowel_count)
    print("Consonants:", consonant_count)
    print("Spaces, digits, and punctuation are not counted.")


def q35():
    word = input("Enter a word: ")

    if word == word[::-1]:
        print(f"'{word}' is a palindrome.")
    else:
        print(f"'{word}' is not a palindrome.")


def q36():
    sentence = input("Enter a sentence: ")

    cleaned = ""

    for character in sentence:
        if character.isalnum():
            cleaned += character.lower()

    if cleaned == cleaned[::-1]:
        print("The sentence is a palindrome.")
    else:
        print("The sentence is not a palindrome.")


def q37():
    name = input("Enter a name: ")

    normalized_name = " ".join(name.split()).title()

    print("Normalized name:", normalized_name)


def q38():
    sentence = input("Enter a sentence: ")
    words = sentence.split()

    print("Number of words:", len(words))


def q39():
    sentence = input("Enter a sentence: ")
    words = sentence.split()

    cleaned_words = []

    for word in words:
        cleaned_word = ""

        for character in word:
            if character.isalnum():
                cleaned_word += character

        if cleaned_word != "":
            cleaned_words.append(cleaned_word)

    if len(cleaned_words) == 0:
        print("No words found.")
        return

    longest_word = cleaned_words[0]

    for word in cleaned_words:
        if len(word) > len(longest_word):
            longest_word = word

    print("Longest word:", longest_word)
    print("Length:", len(longest_word))


def q40():
    text = input("Enter a string: ")

    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    space_count = 0
    special_count = 0

    for character in text:
        if character.isupper():
            uppercase_count += 1
        elif character.islower():
            lowercase_count += 1
        elif character.isdigit():
            digit_count += 1
        elif character.isspace():
            space_count += 1
        else:
            special_count += 1

    print("Uppercase letters:", uppercase_count)
    print("Lowercase letters:", lowercase_count)
    print("Digits:", digit_count)
    print("Spaces:", space_count)
    print("Special characters:", special_count)


def q41():
    text = input("Enter a string: ")
    result = text.replace(" ", "")

    print("String without spaces:", result)


def q42():
    text = input("Enter a string: ")
    result = " ".join(text.split())

    print("String with repeated spaces removed:", result)


def q43():
    text = input("Enter a string: ")

    if text.isdigit():
        print("The string contains only digits.")
    else:
        print("The string does not contain only digits.")


def q44():
    text = input("Enter a string: ")

    if text.isalpha():
        print("The string contains only alphabetic characters.")
    else:
        print("The string does not contain only alphabetic characters.")


def q45():
    email = input("Enter an email: ")

    if "@" in email and email.endswith((".com", ".org", ".in", ".edu")):
        print("The input looks like a valid email format.")
    else:
        print("The input does not look like a valid email format.")


# ============================================================
# QUESTION MENU
# ============================================================

SOLUTIONS = {
    1: q1, 2: q2, 3: q3, 4: q4, 5: q5, 6: q6, 7: q7, 8: q8, 9: q9, 10: q10,

    11: q11, 12: q12, 13: q13, 14: q14, 15: q15,

    16: q16, 17: q17, 18: q18, 19: q19, 20: q20,
    21: q21, 22: q22, 23: q23, 24: q24, 25: q25,

    26: q26, 27: q27, 28: q28, 29: q29, 30: q30,
    31: q31, 32: q32,

    33: q33, 34: q34, 35: q35, 36: q36, 37: q37, 38: q38,
    39: q39, 40: q40, 41: q41, 42: q42, 43: q43, 44: q44, 45: q45,
}


def main():
    while True:
        print("\n" + "=" * 55)
        print("PYTHON STRING PRACTICE — QUESTIONS 1 TO 45")
        print("Enter a question number (1-45), or 0 to exit.")
        print("=" * 55)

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
            print("Please choose a number between 1 and 45.")
            continue

        print(f"\n--- Running Question {question_number} ---")
        solution()


if __name__ == "__main__":
    main()