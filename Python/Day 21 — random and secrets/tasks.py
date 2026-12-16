"""
random_secrets_projects.py
--------------------------
Ten mini projects using the random and secrets modules.

   1. Dice rolling simulator          6. Lottery number selector
   2. Coin toss simulator             7. Weighted prize draw
   3. Number guessing game            8. Secure six-digit OTP (with expiry)
   4. Random password generator       9. Random quiz application
   5. Student group generator        10. Random data generator (saves CSV)

"""

import csv
import math
import random
import secrets
import string
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each task in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("Mini Projects", 1, 10),
]


def question(number, title):
    """Register a function as task `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  INPUT HELPERS
# ======================================================================
OUT = Path(__file__).resolve().parent / "random_files"


def ask_int(prompt, low=None, high=None, default=None, allow_blank=False):
    """Ask until a whole number in [low, high] is typed.

    Enter returns `default` if one is given, or None when allow_blank is True.
    """
    while True:
        text = input(prompt).strip()
        if not text:
            if default is not None:
                return default
            if allow_blank:
                return None
            print("  Please type a number.")
            continue
        try:
            number = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number.")
            continue
        if low is not None and number < low:
            print(f"  The number must be at least {low}.")
        elif high is not None and number > high:
            print(f"  The number must be at most {high}.")
        else:
            return number


def ask_yes_no(prompt):
    """Return True for y/yes and False for n/no; ask again for anything else."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


# ======================================================================
#  TASK 1 - DICE ROLLING SIMULATOR
# ======================================================================
DICE_FACES = {
    1: ["|       |", "|   o   |", "|       |"],
    2: ["| o     |", "|       |", "|     o |"],
    3: ["| o     |", "|   o   |", "|     o |"],
    4: ["| o   o |", "|       |", "| o   o |"],
    5: ["| o   o |", "|   o   |", "| o   o |"],
    6: ["| o   o |", "| o   o |", "| o   o |"],
}


def roll_die():
    return random.randint(1, 6)


@question(1, "Dice rolling simulator")
def task1():
    rolls = 0
    while True:
        result = roll_die()
        rolls += 1
        print("\n+-------+")
        print("\n".join(DICE_FACES[result]))
        print("+-------+")
        print(f"You rolled a {result}.")
        if not ask_yes_no("Roll again? (y/n): "):
            break
    print(f"\nYou rolled the die {rolls} time{'s' if rolls != 1 else ''} in total.")


# ======================================================================
#  TASK 2 - COIN TOSS SIMULATOR
# ======================================================================
@question(2, "Coin toss simulator")
def task2():
    tosses = ask_int("How many tosses? (1-1,000,000): ", low=1, high=1_000_000)
    counts = {"Heads": 0, "Tails": 0}
    for _ in range(tosses):
        counts[random.choice(["Heads", "Tails"])] += 1
    print(f"\nResults for {tosses:,} toss{'es' if tosses != 1 else ''}:")
    for side, count in counts.items():
        percentage = count / tosses * 100
        print(f"  {side:<6}{count:>9,}   {percentage:6.2f}%  {'#' * round(percentage / 2)}")
    print("A fair coin tends toward 50/50 as the number of tosses grows.")


# ======================================================================
#  TASK 3 - NUMBER GUESSING GAME
# ======================================================================
@question(3, "Number guessing game")
def task3():
    low = ask_int("Lowest number (Enter = 1): ", default=1)
    high = ask_int("Highest number (Enter = 100): ", low=low + 1, default=max(100, low + 1))
    limit = ask_int("Maximum attempts (Enter = unlimited): ", low=1, allow_blank=True)
    secret = random.randint(low, high)
    best_possible = math.ceil(math.log2(high - low + 1))
    print(f"\nI'm thinking of a number from {low} to {high}.")
    print(f"(A perfect strategy needs at most {best_possible} guesses.)")
    attempts = 0
    while limit is None or attempts < limit:
        guess = ask_int(f"Guess #{attempts + 1}: ")
        if not low <= guess <= high:
            print(f"  Out of range - pick a number from {low} to {high}. (Not counted.)")
            continue
        attempts += 1
        if guess < secret:
            print("  Too low!")
        elif guess > secret:
            print("  Too high!")
        else:
            print(f"Correct! You found {secret} in {attempts} attempt{'s' if attempts != 1 else ''}.")
            return
        if limit is not None:
            print(f"  Attempts left: {limit - attempts}")
    print(f"\nOut of attempts! The number was {secret}.")


# ======================================================================
#  TASK 4 - RANDOM PASSWORD GENERATOR
# ======================================================================
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"
ALL_CHARACTERS = string.ascii_letters + string.digits + SYMBOLS


def generate_password(length, guarantee_each=True):
    """Build a password with secrets (a cryptographically secure source)."""
    if guarantee_each:
        if length < 4:
            raise ValueError("Length must be at least 4 to include every character type")
        chars = [secrets.choice(string.ascii_uppercase), secrets.choice(string.ascii_lowercase),
                 secrets.choice(string.digits), secrets.choice(SYMBOLS)]
        chars += [secrets.choice(ALL_CHARACTERS) for _ in range(length - 4)]
        secrets.SystemRandom().shuffle(chars)          # so the guaranteed ones are not always first
        return "".join(chars)
    return "".join(secrets.choice(ALL_CHARACTERS) for _ in range(length))


@question(4, "Random password generator")
def task4():
    length = ask_int("Password length (4-128, Enter = 14): ", low=4, high=128, default=14)
    guarantee = ask_yes_no("Guarantee an uppercase, lowercase, digit and symbol? (y/n): ")
    password = generate_password(length, guarantee)
    print("\nYour password:", password)
    bits = length * math.log2(len(ALL_CHARACTERS))
    print(f"Character pool: {len(ALL_CHARACTERS)} | approximate strength: {bits:.0f} bits")
    print("Tip: store it in a password manager; never reuse it.")


# ======================================================================
#  TASK 5 - STUDENT GROUP GENERATOR
# ======================================================================
def split_simple(names, groups):
    """Basic version: fixed-size slices. May leave a short last group or fewer groups."""
    shuffled = names[:]
    random.shuffle(shuffled)
    size = -(-len(shuffled) // groups)                 # ceiling division
    return [shuffled[i:i + size] for i in range(0, len(shuffled), size)]


def split_equal(names, groups):
    """Extension: group sizes differ by at most one student."""
    shuffled = names[:]
    random.shuffle(shuffled)
    base, extra = divmod(len(shuffled), groups)
    result, start = [], 0
    for index in range(groups):
        size = base + (1 if index < extra else 0)      # the first `extra` groups get one more
        result.append(shuffled[start:start + size])
        start += size
    return result


@question(5, "Student group generator")
def task5():
    text = input("Student names, separated by commas: ")
    names = [name.strip() for name in text.split(",") if name.strip()]
    if len(names) < 2:
        print("Please enter at least two names.")
        return
    if len(set(names)) != len(names):
        print("Note: some names appear more than once; they are treated as separate students.")
    groups = ask_int(f"Number of groups (1-{len(names)}): ")
    if not 1 <= groups <= len(names):
        print(f"Cannot make {groups} groups from {len(names)} students.")
        return
    equal = ask_yes_no("Make group sizes as equal as possible? (y/n): ")
    result = split_equal(names, groups) if equal else split_simple(names, groups)
    print()
    for number, members in enumerate(result, start=1):
        print(f"Group {number} ({len(members)}): {', '.join(members)}")
    if len(result) < groups:
        print(f"\nOnly {len(result)} groups were possible with simple slicing - "
              "answer 'y' above for equal groups.")


# ======================================================================
#  TASK 6 - LOTTERY NUMBER SELECTOR
# ======================================================================
@question(6, "Lottery number selector")
def task6():
    low = ask_int("Lowest number (Enter = 1): ", default=1)
    high = ask_int("Highest number (Enter = 49): ", low=low, default=max(49, low))
    available = high - low + 1
    count = ask_int(f"How many numbers to pick (1-{available}, Enter = {min(6, available)}): ",
                    low=1, high=available, default=min(6, available))
    picks = sorted(random.sample(range(low, high + 1), count))      # sample never repeats a number
    print("\nYour numbers:", "  ".join(f"{n:>2}" for n in picks))
    print(f"Chance of matching all of them: 1 in {math.comb(available, count):,}")


# ======================================================================
#  TASK 7 - WEIGHTED PRIZE DRAW
# ======================================================================
PRIZES = ["Sticker", "Coffee voucher", "Headphones", "Laptop"]
WEIGHTS = [50, 30, 15, 5]


def run_draws(draws):
    """Return {prize: count} after `draws` weighted draws."""
    counts = {prize: 0 for prize in PRIZES}
    for _ in range(draws):
        counts[random.choices(PRIZES, weights=WEIGHTS)[0]] += 1
    return counts


def print_draw_table(counts, draws):
    total_weight = sum(WEIGHTS)
    print(f"  {'Prize':<16}{'Expected':>10}{'Count':>9}{'Actual':>10}")
    for prize, weight in zip(PRIZES, WEIGHTS):
        print(f"  {prize:<16}{weight / total_weight:>10.1%}{counts[prize]:>9,}{counts[prize] / draws:>10.1%}")


@question(7, "Weighted prize draw")
def task7():
    print("Prize odds:", ", ".join(f"{p} {w}%" for p, w in zip(PRIZES, WEIGHTS)))
    draws = ask_int("Number of draws (Enter = 20): ", low=1, high=1_000_000, default=20)
    print(f"\nYour {draws:,} draws:")
    print_draw_table(run_draws(draws), draws)
    print("\nNow 100,000 draws for comparison:")
    print_draw_table(run_draws(100_000), 100_000)
    print("\nWhy the small run looks off: each draw is independent and random, so a few draws "
          "can easily land away from the expected shares (for example, no Laptop at all or two in "
          "a row). By the law of large numbers, the more draws you make, the closer the actual "
          "percentages get to the weights.")


# ======================================================================
#  TASK 8 - SECURE SIX-DIGIT OTP
# ======================================================================
OTP_DIGITS = 6
OTP_VALIDITY_SECONDS = 60
OTP_MAX_ATTEMPTS = 3


def generate_otp(digits=OTP_DIGITS):
    """A random numeric code with leading zeros preserved (as a string)."""
    return f"{secrets.randbelow(10 ** digits):0{digits}d}"


def otp_matches(entered, expected):
    """Constant-time comparison; encoding to bytes also copes with odd characters."""
    return secrets.compare_digest(entered.encode("utf-8"), expected.encode("utf-8"))


@question(8, "Secure six-digit OTP generator")
def task8():
    otp = generate_otp()
    expires = datetime.now(timezone.utc) + timedelta(seconds=OTP_VALIDITY_SECONDS)
    print(f"(Simulated SMS) Your one-time code is: {otp}")
    print(f"It expires at {expires:%H:%M:%S} UTC ({OTP_VALIDITY_SECONDS} seconds from now).")
    print(f"Leading zeros matter: the code '004217' would shrink to {int('004217')} if stored as an integer.")
    verified = False
    for attempt in range(1, OTP_MAX_ATTEMPTS + 1):
        if datetime.now(timezone.utc) > expires:
            print("\nThis code has expired. Request a new one.")
            return
        entered = input(f"\nEnter the OTP (attempt {attempt}/{OTP_MAX_ATTEMPTS}): ").strip()
        if not (entered.isdigit() and len(entered) == OTP_DIGITS):
            print(f"  The code has exactly {OTP_DIGITS} digits.")
        elif otp_matches(entered, otp):
            verified = True
            break
        else:
            print("  Incorrect code.")
    if verified:
        print("OTP verified. Access granted!")
    elif datetime.now(timezone.utc) > expires:
        print("\nThis code has expired. Request a new one.")
    else:
        print("\nToo many failed attempts. Verification is locked.")


# ======================================================================
#  TASK 9 - RANDOM QUIZ APPLICATION
# ======================================================================
QUIZ_BANK = {
    "Which keyword defines a function in Python?": ["def"],
    "Which built-in function returns the number of items in a list?": ["len", "len()"],
    "What is the result of 7 // 2?": ["3"],
    "Which is immutable: a list or a tuple?": ["tuple", "a tuple"],
    "Which symbol starts a comment in Python?": ["#"],
    "Which module provides random numbers?": ["random"],
    "Which list method adds an item to the end?": ["append", "append()", ".append"],
    "What type does input() always return?": ["str", "string"],
    "Which keyword catches an exception?": ["except"],
    "What does len('hello') return?": ["5"],
}


@question(9, "Random quiz application")
def task9():
    total = ask_int(f"How many questions? (1-{len(QUIZ_BANK)}, Enter = 5): ",
                    low=1, high=len(QUIZ_BANK), default=min(5, len(QUIZ_BANK)))
    chosen = random.sample(list(QUIZ_BANK), total)       # random order, no repeats
    correct, missed = 0, []
    for number, text in enumerate(chosen, start=1):
        answer = input(f"\nQ{number}/{total}: {text}\nYour answer: ").strip().lower()
        if answer in QUIZ_BANK[text]:
            correct += 1
            print("  Correct!")
        else:
            missed.append((text, QUIZ_BANK[text][0]))
            print(f"  Incorrect. The answer is: {QUIZ_BANK[text][0]}")
    print(f"\nFinal score: {correct}/{total} ({correct / total:.0%})  |  incorrect: {len(missed)}")
    if missed:
        print("Review these:")
        for text, answer in missed:
            print(f"  - {text} -> {answer}")


# ======================================================================
#  TASK 10 - RANDOM DATA GENERATOR
# ======================================================================
FIRST_NAMES = ["Asha", "Ravi", "Meena", "John", "Priya", "Kiran", "Sara", "Arjun",
               "Neha", "Omar", "Lakshmi", "David"]


def make_records(count, age_range, score_range):
    return [{"id": number,
             "name": random.choice(FIRST_NAMES),
             "age": random.randint(*age_range),
             "score": random.randint(*score_range)}
            for number in range(1, count + 1)]


@question(10, "Random data generator (with CSV export)")
def task10():
    count = ask_int("Number of records (1-1000, Enter = 8): ", low=1, high=1000, default=8)
    age_low = ask_int("Minimum age (Enter = 18): ", low=1, high=120, default=18)
    age_high = ask_int(f"Maximum age (Enter = {max(25, age_low)}): ", low=age_low, high=120,
                       default=max(25, age_low))
    score_low = ask_int("Minimum score (Enter = 40): ", low=0, high=100, default=40)
    score_high = ask_int("Maximum score (Enter = 100): ", low=score_low, high=100, default=100)
    records = make_records(count, (age_low, age_high), (score_low, score_high))
    print(f"\n{'ID':<5}{'Name':<12}{'Age':<6}{'Score':<6}")
    print("-" * 29)
    for record in records[:50]:
        print(f"{record['id']:<5}{record['name']:<12}{record['age']:<6}{record['score']:<6}")
    if len(records) > 50:
        print(f"... and {len(records) - 50} more records")
    print(f"\nAverage score: {sum(r['score'] for r in records) / len(records):.1f}")
    if ask_yes_no("Save to a CSV file? (y/n): "):
        OUT.mkdir(exist_ok=True)
        target = OUT / "random_students.csv"
        with open(target, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["id", "name", "age", "score"])
            writer.writeheader()
            writer.writerows(records)
        print("Saved to:", target)


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 54)
    print("      Random & Secrets Mini Projects")
    print("=" * 54)
    for section_name, start, end in SECTIONS:
        print()
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
    show_menu()
    while True:
        choice = input("\nTask number (m = menu, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 10.")
            continue
        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Task {number}: {title} ---")
        try:
            func()
        except (KeyboardInterrupt, EOFError):
            print("\n(Task cancelled.)")


if __name__ == "__main__":
    main()