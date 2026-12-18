"""
collections_practice.py
-----------------------
40 practice demos on the collections module: Counter, defaultdict, deque,
namedtuple, ChainMap, UserDict, UserList and UserString.

  Beginner      (Q1-14)
  Intermediate  (Q15-30)
  Advanced      (Q31-40)
"""

import os
import re
import sys
from collections import ChainMap, Counter, UserDict, UserList, UserString, defaultdict, deque, namedtuple
from contextlib import contextmanager

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("Beginner", 1, 14),
    ("Intermediate", 15, 30),
    ("Advanced", 31, 40),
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
SAMPLE_TEXT = (
    "Python is a popular language. Python is easy to read, and Python is powerful. "
    "Many students learn Python because Python code is clear and short. "
    "A clear language helps students write good code."
)


def tokenize(text):
    """Lower-case words made of letters and apostrophes."""
    return [w.strip("'") for w in re.findall(r"[a-z']+", text.lower()) if w.strip("'")]


def bar(count, scale=1):
    return "#" * max(1, round(count / scale))


def total_of(counter):
    """Counter.total() needs Python 3.10; fall back to sum() on older versions."""
    return counter.total() if hasattr(counter, "total") else sum(counter.values())


def ask_text(prompt, default):
    text = input(prompt).strip()
    return text or default


# ======================================================================
#  BEGINNER
# ======================================================================
@question(1, "Counter from five different values")
def q1():
    counts = Counter(["apple", "banana", "cherry", "date", "elderberry"])
    print(counts)
    print("Each value appears once:", dict(counts))
    print("A missing key counts as zero, without being added:", counts["fig"], "| in counter:", "fig" in counts)


@question(2, "Character frequency in a string")
def q2():
    text = "hello world"
    counts = Counter(text)
    print(counts)
    print("Without spaces:", Counter(ch for ch in text if not ch.isspace()))
    for char, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
        print(f"  {char!r}: {count}")


@question(3, "Word frequency in a sentence")
def q3():
    sentence = "the cat and the hat and the bat"
    counts = Counter(sentence.split())
    for word, count in counts.items():
        print(f"{word:<5}{count}")


@question(4, "Three most common elements")
def q4():
    data = ["red", "blue", "red", "green", "blue", "red", "yellow", "blue", "red", "green"]
    print("Data:", data)
    print("Top 3:", Counter(data).most_common(3))


@question(5, "elements(): rebuild a list")
def q5():
    counts = Counter({"a": 3, "b": 1, "c": 2})
    rebuilt = list(counts.elements())
    print("Counter :", counts)
    print("Elements:", rebuilt, "(each item repeated by its count, grouped together)")
    print("Zero or negative counts are skipped:", list(Counter({"x": 2, "y": 0, "z": -1}).elements()))


@question(6, "total(): total number of counted items")
def q6():
    counts = Counter("mississippi")
    print(counts)
    print("total()       :", total_of(counts))
    print("sum(values()) :", sum(counts.values()), "(same, works on every version)")
    print("distinct items:", len(counts))


@question(7, "defaultdict(int) counting numbers")
def q7():
    counts = defaultdict(int)
    for number in [3, 1, 3, 2, 3, 1]:
        counts[number] += 1                  # a missing key starts at int() == 0
    print(dict(counts))


@question(8, "defaultdict(list): group names by first letter")
def q8():
    groups = defaultdict(list)
    for name in ["Asha", "Anil", "Ravi", "Meena", "Rahul", "Mohan", "Priya"]:
        groups[name[0]].append(name)
    for letter, names in sorted(groups.items()):
        print(f"{letter}: {names}")


@question(9, "deque: add to both ends")
def q9():
    queue = deque([2, 3])
    queue.append(4)                 # right end
    queue.appendleft(1)             # left end
    print(queue)
    queue.extend([5, 6])
    queue.extendleft([0, -1])       # extendleft adds items one by one, so they end up reversed
    print(queue)


@question(10, "deque: remove from both ends")
def q10():
    queue = deque([1, 2, 3, 4, 5])
    print("popleft():", queue.popleft(), "->", queue)
    print("pop()    :", queue.pop(), "->", queue)
    empty = deque()
    try:
        empty.pop()
    except IndexError as err:
        print("Popping an empty deque raises IndexError:", err)


@question(11, "deque: rotate right and left")
def q11():
    queue = deque([1, 2, 3, 4, 5])
    queue.rotate(1)
    print("rotate(1)  (right):", list(queue))
    queue.rotate(-2)
    print("rotate(-2) (left) :", list(queue))
    queue.rotate(0)
    print("rotate(0)  (none) :", list(queue))


@question(12, "namedtuple for a book")
def q12():
    Book = namedtuple("Book", ["title", "author", "price"])
    book = Book("Python Basics", "Asha Rao", 499.5)
    print(book)
    print("By name :", book.title, "|", book.author, "|", book.price)
    print("By index:", book[0], "| unpacking:", *book)
    try:
        book.price = 1
    except AttributeError as err:
        print("Immutable:", err)


@question(13, "namedtuple to dictionary")
def q13():
    Book = namedtuple("Book", "title author price")
    book = Book("Python Basics", "Asha Rao", 499.5)
    print(book._asdict())
    print("As a plain dict:", dict(book._asdict()))
    print("Field names:", Book._fields)


@question(14, "ChainMap from two dictionaries")
def q14():
    user = {"theme": "dark"}
    defaults = {"theme": "light", "language": "en", "font_size": 12}
    settings = ChainMap(user, defaults)         # earlier mappings win
    print("theme    :", settings["theme"], "(from user)")
    print("language :", settings["language"], "(falls back to defaults)")
    print("missing  :", settings.get("volume", "not set"))
    print("keys     :", sorted(settings))
    print("maps     :", settings.maps)


# ======================================================================
#  INTERMEDIATE
# ======================================================================
@question(15, "Word-frequency analyzer")
def q15():
    text = ask_text("Paste some text (Enter = sample text):\n> ", SAMPLE_TEXT)
    words = tokenize(text)
    if not words:
        print("No words found.")
        return
    counts = Counter(words)
    print(f"\nTotal words : {len(words)}")
    print(f"Unique words: {len(counts)}")
    print(f"Longest word: {max(counts, key=len)}")
    print("\nMost common words")
    top = counts.most_common(5)
    for word, count in top:
        print(f"  {word:<12}{count:>3}  {bar(count)}")
    once = sorted(w for w, c in counts.items() if c == 1)
    print(f"\nWords used only once ({len(once)}): {', '.join(once[:12])}{' ...' if len(once) > 12 else ''}")


@question(16, "Common and uncommon elements of two Counters")
def q16():
    first = Counter("abracadabra")
    second = Counter("alacazam")
    print("first :", dict(first))
    print("second:", dict(second))
    print("\nCommon (first & second, minimum counts):", dict(first & second))
    print("Union  (first | second, maximum counts):", dict(first | second))
    print("Only in first :", sorted(set(first) - set(second)))
    print("Only in second:", sorted(set(second) - set(first)))
    print("Extra copies in first (first - second):", dict(first - second))


@question(17, "Counter.subtract() vs the - operator")
def q17():
    a = Counter(apples=4, pears=2, plums=1)
    b = Counter(apples=1, pears=5)
    result = a - b
    print("a - b          :", dict(result), "<- new Counter, only positive counts kept; a unchanged:", dict(a))
    a.subtract(b)
    print("a.subtract(b)  :", dict(a), "<- changed in place, zero and negative counts kept")
    print("Remove non-positive counts with +a:", dict(+a))


INVENTORY_PRICES = {"pen": 10, "notebook": 50, "bag": 700}


def sell(inventory, item, quantity):
    """Remove stock, refusing to oversell."""
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    if inventory[item] < quantity:
        raise ValueError(f"Only {inventory[item]} {item}(s) in stock, cannot sell {quantity}")
    inventory[item] -= quantity


@question(18, "Product inventory with Counter")
def q18():
    inventory = Counter({"pen": 50, "notebook": 20, "bag": 5})
    print("Opening stock:", dict(inventory))
    inventory.update({"pen": 25, "mouse": 10})            # update ADDS to counts
    print("After delivery:", dict(inventory))
    for item, quantity in (("pen", 30), ("bag", 8), ("notebook", 20)):
        try:
            sell(inventory, item, quantity)
            print(f"Sold {quantity} {item}")
        except ValueError as err:
            print("Cannot sell:", err)
    print("Stock now:", dict(+inventory), "(+ hides zero counts)")
    print("Low stock (<= 5):", [item for item, count in inventory.items() if count <= 5])
    print("Total units:", total_of(inventory))


@question(19, "Group employees by department (defaultdict(list))")
def q19():
    staff = [("Asha", "IT"), ("Ravi", "HR"), ("Meena", "IT"), ("John", "Sales"), ("Priya", "HR"), ("Omar", "IT")]
    departments = defaultdict(list)
    for name, department in staff:
        departments[department].append(name)
    for department, names in sorted(departments.items()):
        print(f"{department:<6}({len(names)}): {', '.join(names)}")


@question(20, "Group student subjects (defaultdict(set))")
def q20():
    enrolments = [("Asha", "Math"), ("Asha", "Physics"), ("Ravi", "Math"), ("Asha", "Math"),
                  ("Ravi", "Chemistry"), ("Meena", "Physics"), ("Ravi", "Math")]
    subjects = defaultdict(set)
    students = defaultdict(set)
    for student, subject in enrolments:
        subjects[student].add(subject)           # a set ignores duplicates
        students[subject].add(student)
    print("Subjects per student:")
    for student, taken in sorted(subjects.items()):
        print(f"  {student:<6}{sorted(taken)}")
    print("Students per subject:")
    for subject, names in sorted(students.items()):
        print(f"  {subject:<10}{sorted(names)}")


@question(21, "Task queue with deque")
def q21():
    tasks = deque()
    for task in ("send email", "backup files", "update report"):
        tasks.append(task)                       # enqueue at the right
        print(f"Added   : {task}")
    while tasks:
        print(f"Running : {tasks.popleft()}  (remaining {len(tasks)})")    # dequeue from the left (FIFO)
    print("Queue empty:", not tasks)
    print("popleft() on a deque is O(1); list.pop(0) is O(n).")


@question(22, "Stack with deque")
def q22():
    stack = deque()
    for item in ("a", "b", "c"):
        stack.append(item)                       # push
    print("Stack:", list(stack), "| top:", stack[-1])
    print("pop :", stack.pop(), "->", list(stack))
    print("\nBalanced brackets check (a classic stack use):")
    for text in ("{[()]}", "{[(])}", "((("):
        pairs, opened, ok = {")": "(", "]": "[", "}": "{"}, deque(), True
        for ch in text:
            if ch in "([{":
                opened.append(ch)
            elif ch in pairs:
                if not opened or opened.pop() != pairs[ch]:
                    ok = False
                    break
        print(f"  {text:<8}-> {'balanced' if ok and not opened else 'NOT balanced'}")


@question(23, "Last ten activities with a bounded deque")
def q23():
    recent = deque(maxlen=10)
    for number in range(1, 16):
        recent.append(f"activity {number}")
    print("maxlen:", recent.maxlen, "| items:", len(recent))
    print("Oldest kept:", recent[0], "| newest:", recent[-1])
    print(list(recent))
    print("Older items were discarded automatically from the left.")


@question(24, "Round-robin scheduling with rotate()")
def q24():
    queue = deque([["A", 5], ["B", 2], ["C", 4]])        # [task, time left]
    quantum, clock = 2, 0
    print(f"Time slice = {quantum}")
    while queue:
        task = queue[0]
        used = min(quantum, task[1])
        clock += used
        task[1] -= used
        if task[1] == 0:
            queue.popleft()
            print(f"t={clock:>2}: {task[0]} ran {used} and FINISHED")
        else:
            print(f"t={clock:>2}: {task[0]} ran {used}, {task[1]} left")
            queue.rotate(-1)                               # move the front task to the back


@question(25, "namedtuple with default values")
def q25():
    Employee = namedtuple("Employee", ["name", "department", "salary"], defaults=["General", 30000])
    print(Employee("Asha"))
    print(Employee("Ravi", "IT"))
    print(Employee("Meena", "Sales", 52000))
    print("Defaults:", Employee._field_defaults, "(they apply to the rightmost fields)")


@question(26, "namedtuple _replace()")
def q26():
    Point = namedtuple("Point", "x y z")
    original = Point(1, 2, 3)
    moved = original._replace(x=10, z=30)
    print("original:", original)
    print("moved   :", moved, "(a new tuple; the original is untouched)")


@question(27, "Configuration system with ChainMap")
def q27():
    defaults = {"host": "localhost", "port": 8000, "debug": False}
    user = {"port": 9000}
    config = ChainMap(user, defaults)
    for key in ("host", "port", "debug"):
        source = "user" if key in user else "defaults"
        print(f"{key:<6}= {config[key]!r:<12} (from {source})")
    user["debug"] = True                         # changes show up immediately
    print("After editing user settings, debug =", config["debug"])


@question(28, "ChainMap writes go to the first mapping")
def q28():
    first, second = {"a": 1}, {"a": 100, "b": 2}
    chain = ChainMap(first, second)
    chain["b"] = 20                              # writes to `first` only
    chain["c"] = 3
    print("first :", first)
    print("second:", second, "<- unchanged")
    print("chain['b'] =", chain["b"])
    del chain["a"]                               # deletes from `first` only
    print("after del chain['a']: first =", first, "| chain['a'] =", chain["a"], "(second's value shows through)")
    try:
        del chain["a"]                           # 'a' now exists only in the second mapping
    except KeyError:
        print("A second del chain['a'] raises KeyError: only the first mapping can be modified")


@question(29, "defaultdict[key] vs defaultdict.get(key)")
def q29():
    counts = defaultdict(int)
    print("get('x')      :", counts.get("x"), "| size:", len(counts), "(no default, nothing added)")
    print("'x' in counts :", "x" in counts, "| size:", len(counts))
    print("counts['x']   :", counts["x"], "| size:", len(counts), "<- indexing CREATED the key")
    print("dict:", dict(counts))


class CaseInsensitiveDict(UserDict):
    """A dictionary whose string keys ignore case."""

    def __setitem__(self, key, value):
        super().__setitem__(key.lower(), value)

    def __getitem__(self, key):
        return super().__getitem__(key.lower())

    def __delitem__(self, key):
        super().__delitem__(key.lower())

    def __contains__(self, key):
        return key.lower() in self.data


@question(30, "Custom dictionary with UserDict")
def q30():
    headers = CaseInsensitiveDict({"Content-Type": "text/html"})
    headers["ACCEPT"] = "*/*"
    print("data stored :", headers.data)
    print("headers['content-type']:", headers["content-type"])
    print("'Accept' in headers    :", "Accept" in headers)
    print("get('ACCEPT')          :", headers.get("ACCEPT"))
    del headers["CONTENT-TYPE"]
    print("after delete:", dict(headers))


# ======================================================================
#  ADVANCED
# ======================================================================
@question(31, "Text analyzer: totals and top ten words")
def q31():
    text = ask_text("Paste a paragraph (Enter = sample text):\n> ", SAMPLE_TEXT * 2)
    words = tokenize(text)
    if not words:
        print("No words found.")
        return
    counts = Counter(words)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    print(f"\nTotal words      : {len(words)}")
    print(f"Unique words     : {len(counts)} ({len(counts) / len(words):.0%} of all words)")
    print(f"Sentences        : {len(sentences)}")
    print(f"Average word size: {sum(map(len, words)) / len(words):.1f} letters")
    print("\nTop ten words")
    for rank, (word, count) in enumerate(counts.most_common(10), start=1):
        print(f"  {rank:>2}. {word:<12}{count:>3}  {count / len(words):>6.1%}")


@question(32, "Compare two paragraphs with Counter operations")
def q32():
    one = "The sun rises in the east and the sun sets in the west. The day is bright."
    two = "The moon rises at night and the moon sets at dawn. The night is dark."
    first, second = Counter(tokenize(one)), Counter(tokenize(two))
    shared = first & second
    print("Shared words (lowest count in each):", dict(shared))
    print("Only in paragraph 1:", sorted(set(first) - set(second)))
    print("Only in paragraph 2:", sorted(set(second) - set(first)))
    print("\nFrequency differences (paragraph 1 - paragraph 2):")
    for word in sorted(set(first) | set(second)):
        difference = first[word] - second[word]
        if difference:
            print(f"  {word:<7}{first[word]} vs {second[word]}  ({difference:+d})")
    union = set(first) | set(second)
    print(f"\nVocabulary overlap (Jaccard): {len(set(first) & set(second)) / len(union):.0%}")


@question(33, "Voting system with winners and ties")
def q33():
    candidates = ["Asha", "Ravi", "Meena"]
    sample = "Asha, Ravi, Asha, Meena, Ravi, Asha, ravi, Meena, Zoe, , Ravi, Meena"
    text = ask_text(f"Votes for {candidates}, comma separated (Enter = sample):\n> ", sample)
    lookup = {name.lower(): name for name in candidates}
    votes, invalid = Counter(), 0
    for raw in text.split(","):
        name = lookup.get(raw.strip().lower())
        if name:
            votes[name] += 1
        else:
            invalid += 1
    total = total_of(votes)
    print(f"\nValid votes: {total} | invalid or blank: {invalid}")
    for name in candidates:
        print(f"  {name:<7}{votes[name]:>3}  {votes[name] / total if total else 0:>6.1%}  {bar(votes[name])}")
    if not total:
        print("No valid votes were cast.")
        return
    top = max(votes.values())
    winners = sorted(name for name, count in votes.items() if count == top)
    if len(winners) == 1:
        print(f"\nWinner: {winners[0]} with {top} votes")
    else:
        print(f"\nIt is a TIE between {' and '.join(winners)} with {top} votes each")


@question(34, "Shopping-cart inventory manager")
def q34():
    stock = Counter({"pen": 20, "notebook": 10, "bag": 3, "mouse": 5})
    cart = Counter()
    while True:
        print("\n1) Stock  2) Add to cart  3) Remove from cart  4) View cart  5) Checkout  6) Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            for item, quantity in stock.items():
                print(f"  {item:<9}{quantity:>3} in stock  (Rs. {INVENTORY_PRICES.get(item, 100)})")
        elif choice in ("2", "3"):
            item = input("Item: ").strip().lower()
            if item not in stock:
                print("  Unknown item.")
                continue
            try:
                quantity = int(input("Quantity: "))
                if quantity <= 0:
                    raise ValueError
            except ValueError:
                print("  Quantity must be a positive whole number.")
                continue
            if choice == "2":
                if cart[item] + quantity > stock[item]:
                    print(f"  Only {stock[item] - cart[item]} more {item}(s) available.")
                else:
                    cart[item] += quantity
                    print(f"  Added {quantity} {item}.")
            else:
                if cart[item] < quantity:
                    print(f"  You only have {cart[item]} {item}(s) in the cart.")
                else:
                    cart[item] -= quantity
                    print(f"  Removed {quantity} {item}.")
        elif choice == "4":
            items = +cart
            if not items:
                print("  The cart is empty.")
            for item, quantity in items.items():
                price = INVENTORY_PRICES.get(item, 100)
                print(f"  {item:<9}{quantity:>3} x {price:>4} = {quantity * price:>5}")
            print("  Total: Rs.", sum(q * INVENTORY_PRICES.get(i, 100) for i, q in items.items()))
        elif choice == "5":
            items = +cart
            if not items:
                print("  Nothing to check out.")
                continue
            stock.subtract(items)
            print("  Order placed! Remaining stock:", dict(+stock))
            cart.clear()
        elif choice == "6":
            break
        else:
            print("  Invalid choice.")


@question(35, "Sliding window with deque(maxlen=...)")
def q35():
    readings = [20, 22, 21, 25, 30, 28, 27, 35]
    window = deque(maxlen=3)
    print(f"{'Reading':>8}  {'Window':<14}{'Moving average':>15}")
    for value in readings:
        window.append(value)
        print(f"{value:>8}  {str(list(window)):<14}{sum(window) / len(window):>15.2f}")
    print("When the window is full, each new value pushes the oldest one out.")


class Browser:
    """Back/forward navigation with two deques."""

    def __init__(self, home="home", history_limit=50):
        self.current = home
        self.back_stack = deque(maxlen=history_limit)
        self.forward_stack = deque()

    def visit(self, page):
        self.back_stack.append(self.current)
        self.current = page
        self.forward_stack.clear()                # a new visit erases the forward history

    def back(self):
        if not self.back_stack:
            raise ValueError("There is no earlier page")
        self.forward_stack.append(self.current)
        self.current = self.back_stack.pop()

    def forward(self):
        if not self.forward_stack:
            raise ValueError("There is no later page")
        self.back_stack.append(self.current)
        self.current = self.forward_stack.pop()

    def status(self):
        return f"Back: {list(self.back_stack)} | NOW: {self.current} | Forward: {list(reversed(self.forward_stack))}"


@question(36, "Browser back/forward navigation")
def q36():
    browser = Browser()
    print("Commands: visit <page> | back | forward | quit")
    print(browser.status())
    while True:
        command = input("browser> ").strip().split(maxsplit=1)
        if not command:
            continue
        action = command[0].lower()
        try:
            if action == "visit" and len(command) == 2:
                browser.visit(command[1])
            elif action == "back":
                browser.back()
            elif action == "forward":
                browser.forward()
            elif action in ("quit", "q"):
                break
            else:
                print("  Use: visit <page>, back, forward or quit")
                continue
        except ValueError as err:
            print("  ", err)
        print(" ", browser.status())


class QueueFullError(Exception):
    """Raised when adding to a full queue."""


class QueueEmptyError(Exception):
    """Raised when removing from an empty queue."""


class BoundedQueue:
    """FIFO queue with a fixed capacity and an explicit full-queue policy."""

    def __init__(self, capacity, policy="reject"):
        if capacity < 1:
            raise ValueError("Capacity must be at least 1")
        if policy not in ("reject", "drop_oldest"):
            raise ValueError("policy must be 'reject' or 'drop_oldest'")
        self.capacity, self.policy, self._items = capacity, policy, deque()

    def enqueue(self, item):
        if len(self._items) >= self.capacity:
            if self.policy == "reject":
                raise QueueFullError(f"Queue is full ({self.capacity} items)")
            dropped = self._items.popleft()
            self._items.append(item)
            return dropped                       # tell the caller what was discarded
        self._items.append(item)
        return None

    def dequeue(self):
        if not self._items:
            raise QueueEmptyError("Queue is empty")
        return self._items.popleft()

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"BoundedQueue({list(self._items)}, capacity={self.capacity}, policy={self.policy!r})"


@question(37, "Queue with a maximum capacity")
def q37():
    print("Policy 'reject': a full queue refuses new items")
    queue = BoundedQueue(3)
    for job in ("job1", "job2", "job3", "job4"):
        try:
            queue.enqueue(job)
            print(f"  enqueued {job}")
        except QueueFullError as err:
            print(f"  could not enqueue {job}: {err}")
    print("  ", queue, "| dequeue ->", queue.dequeue())

    print("\nPolicy 'drop_oldest': make room by discarding the oldest item")
    queue = BoundedQueue(3, policy="drop_oldest")
    for job in ("job1", "job2", "job3", "job4"):
        dropped = queue.enqueue(job)
        print(f"  enqueued {job}" + (f", dropped {dropped}" if dropped else ""))

    print("\nCompare deque(maxlen=3): it silently discards the oldest item without telling you")
    silent = deque(["job1", "job2", "job3"], maxlen=3)
    silent.append("job4")
    print("  ", silent)
    empty = BoundedQueue(2)
    try:
        empty.dequeue()
    except QueueEmptyError as err:
        print("\nDequeue from an empty queue:", err)


class PositiveList(UserList):
    """A list that only accepts positive numbers (validated before any change)."""

    @staticmethod
    def _check(value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"Only numbers are allowed, got {type(value).__name__}: {value!r}")
        if value <= 0:
            raise ValueError(f"Only positive numbers are allowed, got {value}")
        return value

    def __init__(self, initlist=None):
        super().__init__()
        if initlist is not None:
            self.extend(initlist)

    def append(self, item):
        super().append(self._check(item))

    def insert(self, index, item):
        super().insert(index, self._check(item))

    def extend(self, items):
        items = list(items)
        for item in items:                        # validate everything first, so a failure changes nothing
            self._check(item)
        super().extend(items)

    def __setitem__(self, index, value):
        if isinstance(index, slice):
            value = [self._check(v) for v in value]
        else:
            value = self._check(value)
        super().__setitem__(index, value)

    def __iadd__(self, other):
        self.extend(other)
        return self


@question(38, "Custom list with UserList (positive numbers only)")
def q38():
    numbers = PositiveList([3, 1.5, 7])
    print("Start:", numbers)
    attempts = [
        ("append(10)", lambda: numbers.append(10)),
        ("append(-2)", lambda: numbers.append(-2)),
        ("append('x')", lambda: numbers.append("x")),
        ("insert(0, 0)", lambda: numbers.insert(0, 0)),
        ("extend([4, 5, -6])", lambda: numbers.extend([4, 5, -6])),
        ("numbers[1] = -1", lambda: numbers.__setitem__(1, -1)),
        ("numbers += [8, 9]", lambda: numbers.__iadd__([8, 9])),
        ("PositiveList([1, 0])", lambda: PositiveList([1, 0])),
    ]
    for label, action in attempts:
        try:
            action()
            print(f"{label:<22} OK       -> {numbers}")
        except (TypeError, ValueError) as err:
            print(f"{label:<22} REJECTED -> {err}")
    print("Normal list features still work: sum =", sum(numbers), "| sorted:", sorted(numbers))


class SmartString(UserString):
    """A string with a few extra helpers."""

    def word_count(self):
        return len(self.data.split())

    def vowel_count(self):
        return sum(1 for ch in self.data.lower() if ch in "aeiou")

    def reverse(self):
        return self.__class__(self.data[::-1])

    def is_palindrome(self):
        letters = [ch.lower() for ch in self.data if ch.isalnum()]
        return letters == letters[::-1]

    def truncate(self, length, suffix="..."):
        if len(self.data) <= length:
            return self.__class__(self.data)
        return self.__class__(self.data[:max(0, length - len(suffix))] + suffix)

    def mask(self, visible=4, symbol="*"):
        hidden = max(0, len(self.data) - visible)
        return self.__class__(symbol * hidden + self.data[hidden:])


@question(39, "Custom string wrapper with UserString")
def q39():
    text = SmartString("A man, a plan, a canal: Panama")
    print("Text         :", text)
    print("Words        :", text.word_count(), "| vowels:", text.vowel_count())
    print("Palindrome?  :", text.is_palindrome(), "|", SmartString("Python").is_palindrome())
    print("Reversed     :", text.reverse())
    print("Truncated    :", text.truncate(16))
    print("Masked card  :", SmartString("4111111111111234").mask())
    upper = text.upper()
    print("upper() keeps the subclass:", type(upper).__name__, "->", upper.word_count(), "words")
    print("Works with str code:", "Panama" in text, "|", len(text), "|", text[:5], "|", text + "!")


def parse_value(text):
    """Turn environment text into bool, int, float or str."""
    lowered = text.strip().lower()
    if lowered in ("true", "yes", "on"):
        return True
    if lowered in ("false", "no", "off"):
        return False
    for cast in (int, float):
        try:
            return cast(text)
        except ValueError:
            pass
    return text


def env_settings(prefix, environ=None):
    """Collect PREFIX_NAME variables as {'name': value}."""
    environ = os.environ if environ is None else environ
    return {key[len(prefix):].lower(): parse_value(value) for key, value in environ.items() if key.startswith(prefix)}


class LayeredConfig:
    """overrides > user settings > environment > defaults."""

    def __init__(self, defaults, user=None, environment=None):
        self.layers = {"overrides": {}, "user": dict(user or {}),
                       "environment": dict(environment or {}), "defaults": dict(defaults)}
        self.chain = ChainMap(*self.layers.values())

    def __getitem__(self, key):
        return self.chain[key]

    def get(self, key, default=None):
        return self.chain.get(key, default)

    def source(self, key):
        return next((name for name, layer in self.layers.items() if key in layer), None)

    @contextmanager
    def override(self, **values):
        """Temporarily set values; they disappear when the block ends."""
        saved = dict(self.layers["overrides"])
        self.layers["overrides"].update(values)
        try:
            yield self
        finally:
            self.layers["overrides"].clear()
            self.layers["overrides"].update(saved)

    def show(self):
        print(f"  {'setting':<10}{'value':<14}source")
        for key in sorted(self.chain):
            print(f"  {key:<10}{self.chain[key]!r:<14}{self.source(key)}")


@question(40, "Layered configuration system")
def q40():
    defaults = {"host": "localhost", "port": 8000, "debug": False, "timeout": 30, "theme": "light"}
    fake_environment = {"MYAPP_PORT": "9000", "MYAPP_DEBUG": "true", "PATH": "/ignored", "MYAPP_TIMEOUT": "45.5"}
    user = {"theme": "dark", "timeout": 60}
    config = LayeredConfig(defaults, user=user, environment=env_settings("MYAPP_", fake_environment))
    print("Priority: overrides > user > environment > defaults\n")
    config.show()
    print("\nTemporary override for one block:")
    with config.override(port=1234, debug=False):
        print("  inside  -> port:", config["port"], "| debug:", config["debug"], "| source of port:", config.source("port"))
    print("  outside -> port:", config["port"], "| debug:", config["debug"], "| source of port:", config.source("port"))
    print("\nMissing key with a default:", config.get("language", "en"))


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 58)
    print("             Python collections Practice")
    print("=" * 58)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")


def main():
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