"""
practice.py
-----------
50 practice demos on Python file handling.

  A - Opening and writing files        (Q1-8)
  B - Reading files                    (Q9-18)
  C - Appending, searching, copying    (Q19-26)
  D - File modes and pointers          (Q27-34)
  E - Binary files and encoding        (Q35-40)
  F - Exceptions & practical apps      (Q41-50)

All files are created inside a folder called "practice_files" next to this
script, so you can open and inspect them after each demo. Type 'c' in the menu
to delete that folder. Run the file, type a question number (1-50), 'm' for the
menu, or 0 to quit. Needs Python 3.8 or newer.
"""

import io
import os
import shutil
import stat
import struct
import sys
import zlib
from datetime import date, datetime
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - Opening and Writing Files", 1, 8),
    ("B - Reading Files", 9, 18),
    ("C - Appending, Searching and Copying", 19, 26),
    ("D - File Modes and Pointers", 27, 34),
    ("E - Binary Files and Encoding", 35, 40),
    ("F - Exceptions & Practical Applications", 41, 50),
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
WORK = Path(__file__).resolve().parent / "practice_files"


def path(name):
    """Return the full path of a file inside the practice folder."""
    WORK.mkdir(exist_ok=True)
    return WORK / name


def reset(*names):
    """Delete files so a demo always starts from a known state."""
    for name in names:
        path(name).unlink(missing_ok=True)


def show(name, title=None):
    """Print the text content of a file."""
    print(f"--- {title or name} ---")
    print(path(name).read_text(encoding="utf-8").rstrip("\n") or "(empty file)")


SAMPLE_LINES = [
    "Python makes file handling simple.",
    "",
    "Files can be read, written and appended.",
    "Every line ends with a newline character.",
    "Practice makes perfect, so keep practising!",
]


def make_sample(name="poem.txt"):
    """Create the shared sample text file used by the reading demos."""
    with open(path(name), "w", encoding="utf-8") as handle:
        handle.write("\n".join(SAMPLE_LINES) + "\n")
    return path(name)


def find_lines(name, word, ignore_case=False):
    """Return [(line_number, line_text)] for lines containing `word`."""
    needle = word.lower() if ignore_case else word
    found = []
    with open(path(name), "r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, start=1):
            haystack = line.lower() if ignore_case else line
            if needle in haystack:
                found.append((number, line.rstrip("\n")))
    return found


def make_png(width=16, height=16):
    """Build a small valid PNG image in memory (a colour gradient)."""
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    rows = b"".join(
        b"\x00" + b"".join(bytes((x * 255 // (width - 1), y * 255 // (height - 1), 128))
                           for x in range(width))
        for y in range(height)
    )
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


# ======================================================================
#  A - OPENING AND WRITING FILES
# ======================================================================
@question(1, "Create sample.txt and write a message")
def q1():
    with open(path("sample.txt"), "w", encoding="utf-8") as handle:
        handle.write("Hello! This is my first file.\n")
    show("sample.txt")


@question(2, "Write five lines of text")
def q2():
    with open(path("five_lines.txt"), "w", encoding="utf-8") as handle:
        for number in range(1, 6):
            handle.write(f"This is line {number}\n")
    show("five_lines.txt")


@question(3, "Exclusive creation ('x') and FileExistsError")
def q3():
    reset("exclusive.txt")
    for attempt in (1, 2):
        try:
            with open(path("exclusive.txt"), "x", encoding="utf-8") as handle:
                handle.write("Created in exclusive mode.\n")
            print(f"Attempt {attempt}: file created")
        except FileExistsError:
            print(f"Attempt {attempt}: FileExistsError - file already exists, nothing was overwritten")


@question(4, "writelines() with a list of strings")
def q4():
    fruits = ["apple\n", "banana\n", "cherry\n"]
    with open(path("fruits.txt"), "w", encoding="utf-8") as handle:
        handle.writelines(fruits)
    show("fruits.txt")


@question(5, "Why writelines() needs newline characters")
def q5():
    words = ["one", "two", "three"]
    with open(path("no_newlines.txt"), "w", encoding="utf-8") as handle:
        handle.writelines(words)          # writelines does NOT add newlines
    print("Without \\n :", repr(path("no_newlines.txt").read_text(encoding="utf-8")))

    with open(path("with_newlines.txt"), "w", encoding="utf-8") as handle:
        handle.writelines(word + "\n" for word in words)
    print("With \\n    :", repr(path("with_newlines.txt").read_text(encoding="utf-8")))


@question(6, "Overwrite an existing file")
def q6():
    target = path("overwrite.txt")
    target.write_text("Original content that will disappear.\n", encoding="utf-8")
    show("overwrite.txt", "Before")
    with open(target, "w", encoding="utf-8") as handle:     # 'w' erases old content first
        handle.write("New content replaced everything.\n")
    show("overwrite.txt", "After")


@question(7, "Append without removing old content")
def q7():
    target = path("append.txt")
    target.write_text("First line\n", encoding="utf-8")
    with open(target, "a", encoding="utf-8") as handle:
        handle.write("Second line (appended)\n")
        handle.write("Third line (appended)\n")
    show("append.txt")


@question(8, "Append mode creates a missing file")
def q8():
    reset("created_by_append.txt")
    print("Exists before:", path("created_by_append.txt").exists())
    with open(path("created_by_append.txt"), "a", encoding="utf-8") as handle:
        handle.write("Created by append mode.\n")
    print("Exists after :", path("created_by_append.txt").exists())
    show("created_by_append.txt")


# ======================================================================
#  B - READING FILES (all use the shared poem.txt sample)
# ======================================================================
@question(9, "Read the complete file")
def q9():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print(handle.read())


@question(10, "Read only the first ten characters")
def q10():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print(repr(handle.read(10)))


@question(11, "Read the first line with readline()")
def q11():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print("1st call:", repr(handle.readline()))   # note the trailing \n
        print("2nd call:", repr(handle.readline()))   # the blank line


@question(12, "readlines() returns a list")
def q12():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print(handle.readlines())


@question(13, "Read line by line in a loop")
def q13():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        for line in handle:                 # memory-friendly, one line at a time
            print(line, end="")


@question(14, "Display lines with line numbers")
def q14():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, start=1):
            print(f"{number:>2}: {line.rstrip()}")


@question(15, "Count the lines")
def q15():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print("Number of lines:", sum(1 for _ in handle))


@question(16, "Count the words")
def q16():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print("Number of words:", sum(len(line.split()) for line in handle))


@question(17, "Count the characters")
def q17():
    make_sample()
    text = path("poem.txt").read_text(encoding="utf-8")
    print("Characters (with newlines)   :", len(text))
    print("Characters (without newlines):", len(text.replace("\n", "")))
    print("Characters (without spaces)  :", len("".join(text.split())))


@question(18, "Find the longest line")
def q18():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        lines = [line.rstrip("\n") for line in handle]
    longest = max(lines, key=len)
    print(f"Longest line ({len(longest)} characters):")
    print(longest)


# ======================================================================
#  C - APPENDING, SEARCHING AND COPYING
# ======================================================================
@question(19, "Simple diary: append an entry")
def q19():
    entry = input("Write your diary entry: ").strip()
    if not entry:
        print("Nothing written.")
        return
    with open(path("diary.txt"), "a", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print("Saved. Your diary now contains:")
    show("diary.txt")


@question(20, "Search for a word in a file")
def q20():
    make_sample()
    for word in ("Python", "Java"):
        hits = find_lines("poem.txt", word)
        print(f"Searching for {word!r}: {'found on ' + str(len(hits)) + ' line(s)' if hits else 'not found'}")
        for number, line in hits:
            print(f"   line {number}: {line}")


@question(21, "Case-insensitive search")
def q21():
    make_sample()
    print("Case-sensitive   'python':", find_lines("poem.txt", "python") or "not found")
    print("Case-insensitive 'python':", find_lines("poem.txt", "python", ignore_case=True))


@question(22, "Line numbers where a phrase occurs")
def q22():
    make_sample()
    phrase = "makes"
    numbers = [number for number, _ in find_lines("poem.txt", phrase)]
    print(f"{phrase!r} appears on line(s):", numbers or "none")


@question(23, "Copy one text file into another")
def q23():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as source, \
         open(path("poem_copy.txt"), "w", encoding="utf-8") as target:
        for line in source:
            target.write(line)
    same = path("poem.txt").read_text(encoding="utf-8") == path("poem_copy.txt").read_text(encoding="utf-8")
    print("Copy complete. Contents identical:", same)
    show("poem_copy.txt")


@question(24, "Merge two files into a third")
def q24():
    path("part_a.txt").write_text("Content of file A\nSecond line of A\n", encoding="utf-8")
    path("part_b.txt").write_text("Content of file B\nSecond line of B\n", encoding="utf-8")
    with open(path("merged_ab.txt"), "w", encoding="utf-8") as output:
        for name in ("part_a.txt", "part_b.txt"):
            with open(path(name), "r", encoding="utf-8") as source:
                output.write(source.read())
    show("merged_ab.txt")


@question(25, "Diary entries with the current date")
def q25():
    reset("dated_diary.txt")

    def add_entry(text):
        with open(path("dated_diary.txt"), "a", encoding="utf-8") as handle:
            handle.write(f"{date.today()} - {text}\n")

    add_entry("Started learning file handling")
    add_entry("Wrote my first diary program")
    show("dated_diary.txt")


@question(26, "Copy a file, skipping blank lines")
def q26():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as source, \
         open(path("poem_no_blanks.txt"), "w", encoding="utf-8") as target:
        for line in source:
            if line.strip():                # blank/whitespace-only lines are falsy after strip
                target.write(line)
    print("Original lines:", len(path("poem.txt").read_text(encoding="utf-8").splitlines()))
    print("Copied lines  :", len(path("poem_no_blanks.txt").read_text(encoding="utf-8").splitlines()))
    show("poem_no_blanks.txt")


# ======================================================================
#  D - FILE MODES AND POINTERS
# ======================================================================
@question(27, "Difference between 'r', 'w' and 'a'")
def q27():
    target = path("modes.txt")
    reset("modes.txt")
    try:
        open(target, "r", encoding="utf-8")
    except FileNotFoundError:
        print("'r' on a missing file -> FileNotFoundError")

    with open(target, "w", encoding="utf-8") as handle:
        handle.write("first")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write("second")
    print("'w' twice (erases)      ->", repr(target.read_text(encoding="utf-8")))

    with open(target, "a", encoding="utf-8") as handle:
        handle.write(" + third")
    print("'a' (adds to the end)   ->", repr(target.read_text(encoding="utf-8")))

    with open(target, "r", encoding="utf-8") as handle:
        try:
            handle.write("nope")
        except io.UnsupportedOperation:
            print("'r' cannot write        -> io.UnsupportedOperation")


@question(28, "'x' mode and FileExistsError details")
def q28():
    reset("x_demo.txt")
    for _ in range(2):
        try:
            with open(path("x_demo.txt"), "x", encoding="utf-8") as handle:
                handle.write("created\n")
            print("Created x_demo.txt")
        except FileExistsError as err:
            print("FileExistsError:", err.strerror)
            print("File involved  :", Path(err.filename).name)
            print("Error number   :", err.errno)


@question(29, "'r+' mode: read, then write")
def q29():
    target = path("rplus.txt")
    target.write_text("Hello world\nline two\n", encoding="utf-8")
    with open(target, "r+", encoding="utf-8") as handle:
        content = handle.read()
        print("Read   :", repr(content))
        handle.write("APPENDED\n")          # after read() the pointer is at the end
        handle.seek(0)
        handle.write("HELLO")               # overwrites the first 5 characters
    show("rplus.txt", "Final content")


@question(30, "tell(): inspect the stream position")
def q30():
    target = path("positions.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("ABCDEFGHIJ\nKLMNO\n")
    with open(target, "r", encoding="utf-8") as handle:
        print("At start        :", handle.tell())
        handle.read(5)
        print("After read(5)   :", handle.tell())
        handle.readline()
        print("After readline():", handle.tell())
        handle.read()
        print("After read()    :", handle.tell(), "(end of file)")


@question(31, "seek(0): read the file again")
def q31():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print("First read :", repr(handle.read(20)))
        handle.seek(0)                      # rewind to the beginning
        print("After seek(0):", repr(handle.read(20)))


@question(32, "seek() and read() in a binary file")
def q32():
    target = path("alphabet.bin")
    target.write_bytes(b"ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    with open(target, "rb") as handle:
        handle.seek(5)
        print("seek(5), read(5)      :", handle.read(5))
        handle.seek(-3, os.SEEK_END)        # 3 bytes before the end
        print("seek(-3, end), read() :", handle.read())
        handle.seek(10)
        print("Position is now       :", handle.tell())


@question(33, "File attributes: name, mode, closed")
def q33():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        print("name  :", Path(handle.name).name)
        print("mode  :", handle.mode)
        print("closed:", handle.closed, "(inside the with block)")
    print("closed:", handle.closed, "(after the with block)")


@question(34, "Second read() after end-of-file")
def q34():
    make_sample()
    with open(path("poem.txt"), "r", encoding="utf-8") as handle:
        first = handle.read()
        second = handle.read()
        print("First read length :", len(first))
        print("Second read       :", repr(second), "<- empty: the pointer is at the end")
        handle.seek(0)
        print("After seek(0)     :", len(handle.read()), "characters again")


# ======================================================================
#  E - BINARY FILES AND ENCODING
# ======================================================================
@question(35, "Create a binary file from bytes")
def q35():
    data = bytes([72, 101, 108, 108, 111]) + b" binary world" + bytes([0, 255])
    with open(path("data.bin"), "wb") as handle:
        written = handle.write(data)
    print("Bytes written:", written)
    print("File size    :", path("data.bin").stat().st_size)


@question(36, "Read and display the binary file")
def q36():
    if not path("data.bin").exists():
        q35()
    with open(path("data.bin"), "rb") as handle:
        content = handle.read()
    print("Raw bytes   :", content)
    print("As numbers  :", list(content))
    print("Decoded     :", content[:19].decode("utf-8"), "(first 19 bytes)")


@question(37, "Copy an image in binary mode")
def q37():
    source, target = path("image.png"), path("image_copy.png")
    source.write_bytes(make_png())              # a small generated PNG stands in for a photo
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(4096)              # copy in chunks, fine for large files
            if not block:
                break
            dst.write(block)
    print("Source size:", source.stat().st_size, "bytes")
    print("Copy size  :", target.stat().st_size, "bytes")
    print("Identical  :", source.read_bytes() == target.read_bytes())
    print("PNG header :", target.read_bytes()[:8])


@question(38, "UTF-8 with several writing systems")
def q38():
    text = ("English: Hello\nHindi: नमस्ते\nJapanese: こんにちは\n"
            "Arabic: مرحبا\nGreek: Γειά σου\nEmoji: 😀\n")
    with open(path("multilingual.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path("multilingual.txt"), "r", encoding="utf-8") as handle:
        print(handle.read())
    raw = path("multilingual.txt").read_bytes()
    print(f"{len(text)} characters are stored as {len(raw)} bytes (non-English characters need more than one byte).")


@question(39, "Decoding error with the wrong encoding")
def q39():
    path("cafe.txt").write_text("café, naïve, résumé\n", encoding="utf-8")
    try:
        with open(path("cafe.txt"), "r", encoding="ascii") as handle:
            handle.read()
    except UnicodeDecodeError as err:
        print("UnicodeDecodeError:", err)
        print("Reason:", err.reason, "| bad byte at position", err.start)
    print("Reading with the correct encoding works:",
          path("cafe.txt").read_text(encoding="utf-8").strip())


@question(40, "errors='replace' vs strict decoding")
def q40():
    path("broken.txt").write_bytes(b"caf\xe9 au lait\n")      # \xe9 is Latin-1, not valid UTF-8
    try:
        path("broken.txt").read_text(encoding="utf-8")        # strict is the default
    except UnicodeDecodeError as err:
        print("strict (default):", "UnicodeDecodeError -", err.reason)
    print("errors='replace':", repr(path("broken.txt").read_text(encoding="utf-8", errors="replace")))
    print("errors='ignore' :", repr(path("broken.txt").read_text(encoding="utf-8", errors="ignore")))
    print("Correct encoding:", repr(path("broken.txt").read_text(encoding="latin-1")))
    print("'replace' keeps the program running but loses information; the right encoding is best.")


# ======================================================================
#  F - EXCEPTIONS AND PRACTICAL APPLICATIONS
# ======================================================================
@question(41, "Handle FileNotFoundError")
def q41():
    try:
        with open(path("does_not_exist.txt"), "r", encoding="utf-8") as handle:
            print(handle.read())
    except FileNotFoundError:
        print("Sorry, that file does not exist.")


@question(42, "Handle PermissionError")
def q42():
    target = path("readonly.txt")
    target.write_text("protected\n", encoding="utf-8")
    os.chmod(target, stat.S_IREAD)                    # make the file read-only
    try:
        with open(target, "w", encoding="utf-8") as handle:
            handle.write("trying to overwrite")
    except PermissionError as err:
        print("PermissionError:", err.strerror)
    else:
        print("The operating system allowed the write (running as administrator/root?).")
    finally:
        os.chmod(target, stat.S_IWRITE | stat.S_IREAD)  # restore so it can be deleted later

    try:
        open(WORK, "r")                                # opening a folder as a file
    except (PermissionError, IsADirectoryError) as err:
        print(f"Opening a folder -> {type(err).__name__}")


@question(43, "FileExistsError with a fallback name")
def q43():
    reset("report.txt", "report_1.txt")
    path("report.txt").write_text("existing report\n", encoding="utf-8")
    wanted = path("report.txt")
    try:
        with open(wanted, "x", encoding="utf-8") as handle:
            handle.write("new report\n")
    except FileExistsError:
        alternative = path("report_1.txt")
        print(f"{wanted.name} already exists - saving as {alternative.name} instead.")
        with open(alternative, "x", encoding="utf-8") as handle:
            handle.write("new report\n")
    print("Files now:", sorted(p.name for p in WORK.glob("report*.txt")))


# ---- Notes application (used by Q44 and Q45) ----
NOTES_FILE = "notes.txt"


def add_note(text):
    with open(path(NOTES_FILE), "a", encoding="utf-8") as handle:
        handle.write(f"{datetime.now():%Y-%m-%d %H:%M} | {text}\n")


def read_notes():
    try:
        with open(path(NOTES_FILE), "r", encoding="utf-8") as handle:
            return [line.rstrip("\n") for line in handle if line.strip()]
    except FileNotFoundError:
        return []


def search_notes(keyword):
    return [note for note in read_notes() if keyword.lower() in note.lower()]


def print_list(items, empty_message):
    if not items:
        print(empty_message)
    for number, item in enumerate(items, start=1):
        print(f"  {number}. {item}")


@question(44, "Notes app: add and view")
def q44():
    while True:
        print("\nNotes: 1) Add  2) View  3) Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            text = input("Note: ").strip()
            if text:
                add_note(text)
                print("Saved.")
        elif choice == "2":
            print_list(read_notes(), "No notes yet.")
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


@question(45, "Notes app with search")
def q45():
    while True:
        print("\nNotes: 1) Add  2) View  3) Search  4) Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            text = input("Note: ").strip()
            if text:
                add_note(text)
                print("Saved.")
        elif choice == "2":
            print_list(read_notes(), "No notes yet.")
        elif choice == "3":
            keyword = input("Search for: ").strip()
            print_list(search_notes(keyword), f"No notes contain {keyword!r}.")
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


@question(46, "Store student names and marks in a file")
def q46():
    students = [("Asha", 85), ("Ravi", 72), ("Meena", 91)]
    with open(path("students.txt"), "w", encoding="utf-8") as handle:
        for name, marks in students:
            handle.write(f"{name},{marks}\n")
        handle.write("this line is damaged\n")          # to show safe parsing

    print("File content:")
    show("students.txt")
    print("\nReading it back:")
    records = {}
    with open(path("students.txt"), "r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, start=1):
            try:
                name, marks = line.strip().split(",")
                records[name] = int(marks)
            except ValueError:
                print(f"  Skipped line {number}: {line.strip()!r}")
    for name, marks in records.items():
        print(f"  {name:<8}{marks}")
    print(f"Class average: {sum(records.values()) / len(records):.2f}")


@question(47, "Word-frequency counter from a file")
def q47():
    path("article.txt").write_text(
        "Python is easy. Python is powerful, and Python is popular!\n"
        "Files are easy to handle in Python. Is it easy? Yes, it is.\n",
        encoding="utf-8")
    counts = {}
    with open(path("article.txt"), "r", encoding="utf-8") as handle:
        for line in handle:
            for word in line.split():
                word = word.strip(".,!?;:\"'").lower()
                if word:
                    counts[word] = counts.get(word, 0) + 1
    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    print(f"{'Word':<10}Count")
    for word, count in ranked:
        print(f"{word:<10}{count}")
    print("Most frequent:", ranked[0][0], f"({ranked[0][1]} times)")


def write_log(message, level="INFO"):
    """Append one timestamped line to app.log."""
    with open(path("app.log"), "a", encoding="utf-8") as handle:
        handle.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {level:<7} {message}\n")


@question(48, "Log writer with timestamps")
def q48():
    write_log("Application started")
    write_log("User logged in")
    write_log("Disk space is low", "WARNING")
    write_log("Could not save report", "ERROR")
    show("app.log")
    print("(app.log is appended to each time you run this demo.)")


@question(49, "Merge multiple text files")
def q49():
    names = ["chapter1.txt", "chapter2.txt", "chapter3.txt", "missing.txt"]
    for number in (1, 2, 3):
        path(f"chapter{number}.txt").write_text(
            f"Chapter {number}, line 1\nChapter {number}, line 2\n", encoding="utf-8")
    reset("book.txt", "missing.txt")
    merged = 0
    with open(path("book.txt"), "w", encoding="utf-8") as output:
        for name in names:
            try:
                with open(path(name), "r", encoding="utf-8") as source:
                    output.write(f"=== {name} ===\n")
                    output.write(source.read())
                    output.write("\n")
                    merged += 1
            except FileNotFoundError:
                print(f"Skipped {name}: file not found")
    print(f"Merged {merged} of {len(names)} files.")
    show("book.txt")


# ---- Contact book (Q50) ----
CONTACTS_FILE = "contacts.txt"


def add_contact(name, phone):
    if "|" in name or "|" in phone:
        raise ValueError("The '|' character is not allowed")
    with open(path(CONTACTS_FILE), "a", encoding="utf-8") as handle:
        handle.write(f"{name}|{phone}\n")


def all_contacts():
    try:
        with open(path(CONTACTS_FILE), "r", encoding="utf-8") as handle:
            return [tuple(line.rstrip("\n").split("|", 1)) for line in handle if "|" in line]
    except FileNotFoundError:
        return []


def search_contacts(term):
    return [c for c in all_contacts() if term.lower() in c[0].lower() or term in c[1]]


def print_contacts(contacts):
    if not contacts:
        print("No contacts found.")
    for name, phone in contacts:
        print(f"  {name:<15}{phone}")


@question(50, "Contact book: add, display, search")
def q50():
    while True:
        print("\nContacts: 1) Add  2) Display  3) Search  4) Back")
        choice = input("Choice: ").strip()
        if choice == "1":
            name, phone = input("Name : ").strip(), input("Phone: ").strip()
            try:
                if not name or not phone:
                    raise ValueError("Name and phone are both required")
                add_contact(name, phone)
                print("Contact saved.")
            except ValueError as err:
                print("Not saved:", err)
        elif choice == "2":
            print_contacts(all_contacts())
        elif choice == "3":
            print_contacts(search_contacts(input("Search for: ").strip()))
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 58)
    print("            Python File Handling Practice")
    print("=" * 58)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")
    print(f"\nFiles are saved in: {WORK}")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")    # so Q38 prints non-English text on Windows
    except (AttributeError, ValueError):
        pass
    show_menu()
    while True:
        choice = input("\nQuestion number (m = menu, c = delete practice files, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if choice == "c":
            shutil.rmtree(WORK, ignore_errors=True)
            print("Practice folder deleted.")
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 50.")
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