"""
random_practice.py
------------------
40 practice demos on the random and secrets modules.

  Beginner      (Q1-12)
  Intermediate  (Q13-25)
  Advanced      (Q26-40)

"""

import csv
import hashlib
import math
import random
import secrets
import statistics
import string
import sys
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("Beginner", 1, 12),
    ("Intermediate", 13, 25),
    ("Advanced", 26, 40),
]


def question(number, title):
    """Register a function as demo `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  HELPERS
# ======================================================================
OUT = Path(__file__).resolve().parent / "random_practice_files"


def ask_int(prompt, low=None, high=None, default=None):
    """Ask until a whole number in [low, high] is typed (Enter = default)."""
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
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


FOODS = ["pizza", "biryani", "pasta", "dosa", "sushi"]
STUDENTS = ["Asha", "Ravi", "Meena", "John", "Priya", "Kiran", "Sara", "Arjun",
            "Neha", "Omar", "Lakshmi", "David", "Zoya", "Vikram", "Tara"]


# ======================================================================
#  BEGINNER
# ======================================================================
@question(1, "Random integer from 1 to 100")
def q1():
    print(random.randint(1, 100))


@question(2, "Six-sided dice roll")
def q2():
    print("You rolled:", random.randint(1, 6))


@question(3, "Coin toss")
def q3():
    print(random.choice(["Heads", "Tails"]))


@question(4, "Random favourite food")
def q4():
    print("Foods:", FOODS)
    print("Tonight's dinner:", random.choice(FOODS))


@question(5, "Random character from your string")
def q5():
    text = input("Type some text: ")
    if not text:
        print("The text is empty - nothing to choose from.")
        return
    print("Random character:", repr(random.choice(text)))


@question(6, "Random float between 0 and 1")
def q6():
    print(random.random(), "(always 0.0 <= x < 1.0)")


@question(7, "Random even number from 2 to 50")
def q7():
    print(random.randrange(2, 51, 2))          # start 2, stop 51 (excluded), step 2


@question(8, "Random odd number from 1 to 49")
def q8():
    print(random.randrange(1, 50, 2))


@question(9, "Shuffle a list of five numbers")
def q9():
    numbers = [1, 2, 3, 4, 5]
    print("Before:", numbers)
    random.shuffle(numbers)                    # shuffles IN PLACE and returns None
    print("After :", numbers)


@question(10, "Three unique items from ten")
def q10():
    items = [f"item{n}" for n in range(1, 11)]
    print(random.sample(items, 3))


@question(11, "randint() vs randrange()")
def q11():
    trials = 10_000
    tests = {
        "randint(1, 3)      ": lambda: random.randint(1, 3),
        "randrange(1, 3)    ": lambda: random.randrange(1, 3),
        "randrange(0, 10, 5)": lambda: random.randrange(0, 10, 5),
    }
    for label, make in tests.items():
        print(f"{label} -> values seen: {sorted({make() for _ in range(trials)})}")
    print("\nrandint(a, b) includes BOTH ends. randrange(a, b) stops before b, like range(), "
          "and also accepts a step.")


@question(12, "random.seed() makes a sequence repeatable")
def q12():
    for seed in (42, 42, 7):
        random.seed(seed)
        print(f"seed({seed:>2}) ->", [random.randint(1, 100) for _ in range(5)])
    print("Same seed, same sequence. A different seed gives a different one.")
    random.seed()                              # re-seed from the system again


# ======================================================================
#  INTERMEDIATE
# ======================================================================
@question(13, "Guessing game with an attempt limit")
def q13():
    low, high, limit = 1, 50, 7
    secret = random.randint(low, high)
    print(f"I'm thinking of a number from {low} to {high}. You have {limit} attempts.")
    for attempt in range(1, limit + 1):
        guess = ask_int(f"Attempt {attempt}/{limit}: ", low=low, high=high)
        if guess == secret:
            print(f"Correct! You won in {attempt} attempt{'s' if attempt != 1 else ''}.")
            return
        print("  Too low!" if guess < secret else "  Too high!")
    print(f"Out of attempts. The number was {secret}.")


@question(14, "1,000 dice rolls: count each face")
def q14():
    counts = Counter(random.randint(1, 6) for _ in range(1000))
    for face in range(1, 7):
        print(f"  {face}: {counts[face]:>4}  {'#' * (counts[face] // 5)}")
    print("Total:", sum(counts.values()))


@question(15, "100 coin tosses: percentage of each side")
def q15():
    tosses = [random.choice(["Heads", "Tails"]) for _ in range(100)]
    for side in ("Heads", "Tails"):
        count = tosses.count(side)
        print(f"{side}: {count} ({count / len(tosses):.0%})")


@question(16, "Five winners without repetition")
def q16():
    winners = random.sample(STUDENTS, 5)
    print("Participants:", len(STUDENTS))
    for place, name in enumerate(winners, start=1):
        print(f"  Winner {place}: {name}")


@question(17, "Random question selector (no repeats)")
def q17():
    questions = [
        "What is the difference between a list and a tuple?",
        "Explain what a function's return value is.",
        "When would you use a dictionary instead of a list?",
        "What does the 'with' statement do for files?",
        "Describe how try/except works.",
        "What is a list comprehension?",
        "What is the purpose of __name__ == '__main__'?",
        "How do positional and keyword arguments differ?",
    ]
    pool = questions[:]
    random.shuffle(pool)                       # shuffle once, then deal from the end
    asked = 0
    while pool:
        if input("\nPress Enter for the next question (q = stop): ").strip().lower() == "q":
            break
        asked += 1
        print(f"Question {asked}/{len(questions)}: {pool.pop()}")
    print(f"\nSession over: {asked} question(s) asked, none repeated.")
    if not pool:
        print("Every question has been used once.")


@question(18, "Random password with secrets")
def q18():
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*-_=+?"
    for length in (8, 12, 16):
        print(f"{length:>2} characters:", "".join(secrets.choice(alphabet) for _ in range(length)))


@question(19, "Six-digit OTP with leading zeros")
def q19():
    for _ in range(5):
        print(f"{secrets.randbelow(1_000_000):06d}")
    print("\nWhy the format matters:")
    print("  str(7)          ->", repr(str(7)))
    print("  format(7, '06d')->", repr(format(7, "06d")))


@question(20, "Weighted selection (four outcomes)")
def q20():
    outcomes = ["Common", "Uncommon", "Rare", "Legendary"]
    weights = [60, 25, 10, 5]
    drops = random.choices(outcomes, weights=weights, k=20)
    print("20 drops:", ", ".join(drops))
    counts = Counter(drops)
    for outcome, weight in zip(outcomes, weights):
        print(f"  {outcome:<10}expected {weight:>2}%  got {counts[outcome]:>2} of 20")


@question(21, "Groups of a specified size")
def q21():
    for size in (3, 4):
        shuffled = random.sample(STUDENTS, len(STUDENTS))
        groups = [shuffled[i:i + size] for i in range(0, len(shuffled), size)]
        print(f"\nGroup size {size} -> {len(groups)} groups")
        for number, group in enumerate(groups, start=1):
            print(f"  Group {number}: {', '.join(group)}")
    print("\nWhen the class does not divide evenly, the last group is smaller.")


@question(22, "Shuffled copy, original unchanged")
def q22():
    original = [1, 2, 3, 4, 5, 6]
    shuffled_copy = random.sample(original, k=len(original))   # new list
    print("Original     :", original)
    print("Shuffled copy:", shuffled_copy)
    print("Original unchanged:", original == [1, 2, 3, 4, 5, 6])


@question(23, "Two Random instances with different seeds")
def q23():
    first, second = random.Random(1), random.Random(2)
    print("Random(1):", [first.randint(1, 100) for _ in range(5)])
    print("Random(2):", [second.randint(1, 100) for _ in range(5)])
    again = random.Random(1)
    print("Random(1) again:", [again.randint(1, 100) for _ in range(5)])
    print("Each instance has its own private state, so they never disturb each other.")


@question(24, "Save and restore generator state")
def q24():
    rng = random.Random(123)
    rng.random()                               # advance a little
    saved = rng.getstate()
    later = rng.random()
    print("Value after saving the state:", later)
    rng.setstate(saved)
    restored = rng.random()
    print("After restoring the state   :", restored)
    print("Identical:", later == restored)


@question(25, "Unique random numbers in a range")
def q25():
    numbers = set(random.sample(range(1, 51), 8))
    print("As a set (unordered):", numbers)
    print("Sorted              :", sorted(numbers))
    print("Count:", len(numbers))


# ======================================================================
#  ADVANCED
# ======================================================================
@question(26, "Deck of cards: shuffle and deal five")
def q26():
    suits = ["♠", "♥", "♦", "♣"]
    ranks = ["A"] + [str(n) for n in range(2, 11)] + ["J", "Q", "K"]
    deck = [rank + suit for suit in suits for rank in ranks]
    random.shuffle(deck)
    hand, deck = deck[:5], deck[5:]
    print("Your hand      :", "  ".join(hand))
    print("Cards remaining:", len(deck))


def pick_lottery(low, high, count):
    """Return `count` unique sorted numbers from low..high, or raise ValueError."""
    if low > high:
        raise ValueError(f"The lowest number ({low}) is greater than the highest ({high})")
    available = high - low + 1
    if count < 1:
        raise ValueError("You must pick at least one number")
    if count > available:
        raise ValueError(f"Cannot pick {count} unique numbers from only {available} possibilities")
    return sorted(random.sample(range(low, high + 1), count))


@question(27, "Lottery selector with validation")
def q27():
    for low, high, count in ((1, 49, 6), (10, 5, 3), (1, 10, 15), (1, 10, 0), (1, 6, 6)):
        try:
            print(f"{low}-{high}, pick {count}: {pick_lottery(low, high, count)}")
        except ValueError as err:
            print(f"{low}-{high}, pick {count}: ERROR - {err}")


@question(28, "10,000 dice rolls vs expected")
def q28():
    rolls = 10_000
    counts = Counter(random.randint(1, 6) for _ in range(rolls))
    expected = rolls / 6
    chi_square = 0
    print(f"{'Face':<6}{'Observed':>9}{'Expected':>10}{'Difference':>12}")
    for face in range(1, 7):
        chi_square += (counts[face] - expected) ** 2 / expected
        print(f"{face:<6}{counts[face]:>9}{expected:>10.1f}{counts[face] - expected:>+12.1f}")
    print(f"\nChi-square statistic: {chi_square:.2f}")
    print("For a fair die this stays below about 11.07 in 95% of runs (5 degrees of freedom).")


@question(29, "Weighted prize simulator vs weights")
def q29():
    prizes = ["Sticker", "Voucher", "Headphones", "Laptop"]
    weights = [50, 30, 15, 5]
    draws = 10_000
    counts = Counter(random.choices(prizes, weights=weights, k=draws))
    print(f"{'Prize':<12}{'Weight':>8}{'Observed':>10}{'Share':>9}")
    for prize, weight in zip(prizes, weights):
        print(f"{prize:<12}{weight:>7}%{counts[prize]:>10}{counts[prize] / draws:>9.1%}")


@question(30, "Password with every character type")
def q30():
    symbols = "!@#$%^&*()-_=+[]{};:,.?/"
    pool = string.ascii_letters + string.digits + symbols
    length = 14
    chars = [secrets.choice(string.ascii_uppercase), secrets.choice(string.ascii_lowercase),
             secrets.choice(string.digits), secrets.choice(symbols)]
    chars += [secrets.choice(pool) for _ in range(length - 4)]
    secrets.SystemRandom().shuffle(chars)
    password = "".join(chars)
    print("Password:", password)
    print("Has uppercase:", any(c.isupper() for c in password),
          "| lowercase:", any(c.islower() for c in password),
          "| digit:", any(c.isdigit() for c in password),
          "| symbol:", any(c in symbols for c in password))


@question(31, "Invitation tokens: token_urlsafe()")
def q31():
    for _ in range(3):
        token = secrets.token_urlsafe(16)          # 16 random bytes -> about 22 URL-safe characters
        print(f"https://example.com/invite/{token}   ({len(token)} chars)")
    print("Only letters, digits, '-' and '_' appear, so tokens are safe inside URLs.")


def hash_token(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


@question(32, "Token verification with compare_digest()")
def q32():
    token = secrets.token_urlsafe(16)
    stored_hash = hash_token(token)                # store only a hash, never the raw token
    print("Token sent to the user :", token)
    print("Hash kept in database  :", stored_hash[:24] + "...")
    tampered = token[:-1] + ("A" if token[-1] != "A" else "B")
    for label, supplied in (("correct token", token), ("tampered token", tampered), ("empty token", "")):
        ok = secrets.compare_digest(hash_token(supplied), stored_hash)
        print(f"  {label:<15}-> {'ACCEPTED' if ok else 'rejected'}")
    print("compare_digest takes the same time however many characters match, which prevents timing attacks.")


class OtpSession:
    """One-time code with an expiry time, limited attempts and single use."""

    def __init__(self, ttl_seconds=60, max_attempts=3, issued_at=None):
        self.code = f"{secrets.randbelow(1_000_000):06d}"
        self.issued_at = issued_at or datetime.now(timezone.utc)
        self.expires_at = self.issued_at + timedelta(seconds=ttl_seconds)
        self.attempts_left = max_attempts
        self.used = False

    def verify(self, entered, now=None):
        now = now or datetime.now(timezone.utc)
        if self.used:
            return "rejected: this code was already used"
        if now > self.expires_at:
            return "rejected: the code has expired"
        if self.attempts_left <= 0:
            return "rejected: too many attempts, code locked"
        self.attempts_left -= 1
        if secrets.compare_digest(entered.encode(), self.code.encode()):
            self.used = True
            return "ACCEPTED"
        return f"wrong code ({self.attempts_left} attempt{'s' if self.attempts_left != 1 else ''} left)"


@question(33, "OTP flow: expiry and attempt limit")
def q33():
    start = datetime(2026, 12, 16, 12, 0, 0, tzinfo=timezone.utc)
    print("Scenario 1: correct code on the first try")
    otp = OtpSession(issued_at=start)
    print("  ", otp.verify(otp.code, now=start + timedelta(seconds=10)))
    print("  reuse the same code:", otp.verify(otp.code, now=start + timedelta(seconds=12)))

    print("\nScenario 2: three wrong guesses")
    otp = OtpSession(issued_at=start)
    for _ in range(4):
        print("  ", otp.verify("000000" if otp.code != "000000" else "111111", now=start + timedelta(seconds=5)))
    print("  even the right code now:", otp.verify(otp.code, now=start + timedelta(seconds=6)))

    print("\nScenario 3: right code, but 61 seconds later (simulated clock)")
    otp = OtpSession(ttl_seconds=60, issued_at=start)
    print("  ", otp.verify(otp.code, now=start + timedelta(seconds=61)))


@question(34, "Synthetic student records to CSV")
def q34():
    names = ["Asha", "Ravi", "Meena", "John", "Priya", "Kiran", "Sara", "Arjun"]
    records = [{"id": n, "name": random.choice(names), "age": random.randint(18, 25),
                "marks": random.randint(35, 100)} for n in range(1, 11)]
    OUT.mkdir(exist_ok=True)
    target = OUT / "synthetic_students.csv"
    with open(target, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["id", "name", "age", "marks"])
        writer.writeheader()
        writer.writerows(records)
    print(target.read_text(encoding="utf-8"))
    print("Saved to:", target)


@question(35, "Quiz: sample without replacement, score")
def q35():
    bank = {
        "Which keyword defines a function?": "def",
        "What is 7 // 2?": "3",
        "Which module gives random numbers?": "random",
        "Which type does input() return?": "str",
        "Which keyword catches an exception?": "except",
        "Which list method adds an item at the end?": "append",
    }
    total = ask_int(f"How many questions (1-{len(bank)}, Enter = 4): ", 1, len(bank), default=4)
    score = 0
    for number, text in enumerate(random.sample(list(bank), total), start=1):
        answer = input(f"\nQ{number}/{total}: {text}\nAnswer: ").strip().lower()
        if answer == bank[text]:
            score += 1
            print("  Correct!")
        else:
            print(f"  Wrong. The answer is {bank[text]}.")
    print(f"\nScore: {score}/{total} ({score / total:.0%})")


@question(36, "Board game driven by dice rolls")
def q36():
    finish = 30
    jumps = {3: 11, 6: 17, 9: 18, 14: 4, 19: 8, 25: 13, 27: 5}    # ladders go up, snakes go down
    position, turns = 0, 0
    print(f"Race to square {finish}! Ladders: {[k for k, v in jumps.items() if v > k]}, "
          f"snakes: {[k for k, v in jumps.items() if v < k]}\n")
    while position != finish and turns < 200:
        turns += 1
        roll = random.randint(1, 6)
        target = position + roll
        if target > finish:
            print(f"Turn {turns:>2}: rolled {roll} -> need an exact roll, stay on {position}")
            continue
        landing, note = target, ""
        if landing in jumps:
            note = f"  {'LADDER' if jumps[landing] > landing else 'SNAKE'}! slide to {jumps[landing]}"
            target = jumps[landing]
        print(f"Turn {turns:>2}: rolled {roll} -> square {landing}{note}")
        position = target
    print(f"\nFinished in {turns} turns!" if position == finish else "\nStopped after 200 turns.")


@question(37, "Normal distribution: sample mean")
def q37():
    mu, sigma, n = 170, 10, 1000
    heights = [random.gauss(mu, sigma) for _ in range(n)]
    print(f"Target mean {mu}, standard deviation {sigma}, sample size {n}")
    print(f"Sample mean : {statistics.mean(heights):.2f}")
    print(f"Sample stdev: {statistics.stdev(heights):.2f}")
    buckets = Counter(int(h // 10 * 10) for h in heights)
    for start in sorted(buckets):
        print(f"  {start}-{start + 9}: {'#' * (buckets[start] // 10)} {buckets[start]}")


@question(38, "random.choice() vs secrets.choice()")
def q38():
    options = ["pizza", "pasta", "dosa", "sushi"]
    trials = 20_000
    for label, chooser in (("random.choice ", random.choice), ("secrets.choice", secrets.choice)):
        start = time.perf_counter()
        counts = Counter(chooser(options) for _ in range(trials))
        elapsed = time.perf_counter() - start
        shares = ", ".join(f"{o} {counts[o] / trials:.1%}" for o in options)
        print(f"{label}: {shares}  ({elapsed * 1000:.0f} ms)")
    random.seed(5)
    first = [random.choice(options) for _ in range(4)]
    random.seed(5)
    print("\nrandom with a seed is repeatable:", first == [random.choice(options) for _ in range(4)])
    print("secrets cannot be seeded or replayed.")
    print("For a lunch choice either is fine; random is faster and repeatable, secrets is for security.")
    random.seed()


@question(39, "Repeatable simulation with its own Random")
def q39():
    def simulate(seed, rolls=10):
        rng = random.Random(seed)              # a private generator: not affected by the global one
        return [rng.randint(1, 6) for _ in range(rolls)]

    first = simulate(2026)
    random.random()                            # using the global generator in between changes nothing
    second = simulate(2026)
    other = simulate(2027)
    print("Seed 2026, run 1:", first)
    print("Seed 2026, run 2:", second)
    print("Seed 2027       :", other)
    print("Runs with the same seed match:", first == second)
    print("Tip: pass the Random instance into your functions to keep experiments reproducible.")


def _undo_right(value, shift):
    result = value
    for _ in range(32 // shift + 1):
        result = value ^ (result >> shift)
    return result & 0xFFFFFFFF


def _undo_left(value, shift, mask):
    result = value
    for _ in range(32 // shift + 1):
        result = value ^ ((result << shift) & mask)
    return result & 0xFFFFFFFF


def untemper(value):
    """Reverse the Mersenne Twister output scrambling to recover internal state."""
    value = _undo_right(value, 18)
    value = _undo_left(value, 15, 0xEFC60000)
    value = _undo_left(value, 7, 0x9D2C5680)
    return _undo_right(value, 11)


@question(40, "Why not use random for authentication tokens")
def q40():
    victim = random.Random()                                  # a "token generator" built on random
    seen = [victim.getrandbits(32) for _ in range(624)]       # an attacker observes 624 outputs
    clone = random.Random()
    clone.setstate((3, tuple(untemper(x) for x in seen) + (624,), None))
    print("Attacker saw 624 earlier outputs and rebuilt the generator's internal state.")
    print("Next 3 values from the real generator :", [victim.getrandbits(32) for _ in range(3)])
    print("Next 3 values predicted by the attacker:", [clone.getrandbits(32) for _ in range(3)])
    print("\nThe module random uses the Mersenne Twister: fast and statistically good, but its")
    print("future output is completely determined by its state, and seeds are often guessable")
    print("(a timestamp, for example). Anyone who can see enough outputs can predict every")
    print("later token, including password-reset links and session IDs.")
    print("\nsecrets draws from the operating system's cryptographic generator, which is built")
    print("so that past outputs reveal nothing useful about future ones:")
    print("  secrets.token_urlsafe(16) ->", secrets.token_urlsafe(16))


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 58)
    print("          Python random & secrets Practice")
    print("=" * 58)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")     # so the card suit symbols print on Windows
    except (AttributeError, ValueError):
        pass
    show_menu()
    while True:
        choice = input("\nQuestion number (m = menu, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 40.")
            continue
        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- Q{number}: {title} ---")
        try:
            func()
        except (KeyboardInterrupt, EOFError):
            print("\n(Demo cancelled.)")


if __name__ == "__main__":
    main()