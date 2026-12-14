"""
json_csv_practice.py
--------------------
40 practice demos on working with JSON and CSV files.

  A - JSON basics            (Q1-15)
  B - CSV basics             (Q16-30)
  C - JSON and CSV together  (Q31-40)

All files are created inside a folder called "json_csv_files" next to this
script, so you can open them afterwards. Type 'c' in the menu to delete that
folder. Run the file, type a question number (1-40), 'm' for the menu, or 0 to
quit. Q40 is an interactive student record manager. Needs Python 3.8+.
"""

import csv
import json
import shutil
import sys
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - JSON Basics", 1, 15),
    ("B - CSV Basics", 16, 30),
    ("C - JSON and CSV Together", 31, 40),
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
WORK = Path(__file__).resolve().parent / "json_csv_files"


def path(name):
    """Full path of a file inside the practice folder."""
    WORK.mkdir(exist_ok=True)
    return WORK / name


def show(name, title=None):
    """Print the text content of a file."""
    print(f"--- {title or name} ---")
    print(path(name).read_text(encoding="utf-8").rstrip("\n") or "(empty file)")


def write_json(name, data):
    with open(path(name), "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=4, ensure_ascii=False)


def read_json(name):
    with open(path(name), "r", encoding="utf-8") as handle:
        return json.load(handle)


def write_csv_dicts(name, rows, fieldnames=None):
    """Write a list of dictionaries to a CSV file (header included)."""
    fieldnames = fieldnames or list(rows[0].keys())
    with open(path(name), "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_csv_dicts(name, **options):
    with open(path(name), "r", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, **options))


STUDENTS = [
    {"id": 1, "name": "Asha", "age": 20, "marks": 85, "city": "Pune"},
    {"id": 2, "name": "Ravi", "age": 21, "marks": 72, "city": "Delhi"},
    {"id": 3, "name": "Meena", "age": 19, "marks": 91, "city": "Mumbai"},
    {"id": 4, "name": "John", "age": 22, "marks": 35, "city": "Chennai"},
    {"id": 5, "name": "Priya", "age": 20, "marks": 78, "city": "Kolkata"},
]


def make_students_csv(name="students.csv"):
    """Write the five sample students with csv.writer (also used by Q16)."""
    with open(path(name), "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "name", "age", "marks", "city"])
        for s in STUDENTS:
            writer.writerow([s["id"], s["name"], s["age"], s["marks"], s["city"]])
    return path(name)


def to_number(text):
    """Convert text to int or float; return None if it is empty or invalid."""
    try:
        value = float(text)
    except (TypeError, ValueError):
        return None
    return int(value) if value.is_integer() and "." not in str(text) else value


# ======================================================================
#  A - JSON BASICS
# ======================================================================
@question(1, "Dictionary to JSON string")
def q1():
    person = {"name": "Asha", "age": 20, "city": "Pune", "skills": ["Python", "SQL", "Git"]}
    text = json.dumps(person)
    print(text)
    print("Type:", type(text).__name__)


@question(2, "JSON with four-space indentation")
def q2():
    person = {"name": "Asha", "age": 20, "city": "Pune", "skills": ["Python", "SQL"]}
    print(json.dumps(person, indent=4))


@question(3, "JSON string to Python dictionary")
def q3():
    text = '{"name": "Ravi", "age": 21, "married": false, "spouse": null, "skills": ["C", "Java"]}'
    data = json.loads(text)
    print(data)
    print("Type:", type(data).__name__, "| name =", data["name"])
    print("false became", data["married"], "and null became", data["spouse"])


@question(4, "Access a nested value")
def q4():
    text = ('{"name": "Asha", "address": {"city": "Pune", "geo": {"lat": 18.52, "lng": 73.86}}, '
            '"skills": [{"name": "Python", "level": 4}, {"name": "SQL", "level": 3}]}')
    data = json.loads(text)
    print("City          :", data["address"]["city"])
    print("Latitude      :", data["address"]["geo"]["lat"])
    print("Second skill  :", data["skills"][1]["name"])
    print("Missing (safe):", data.get("contact", {}).get("email", "not provided"))


@question(5, "List of dictionaries to JSON")
def q5():
    print(json.dumps(STUDENTS[:3], indent=2))


@question(6, "Save a dictionary to profile.json")
def q6():
    profile = {"name": "Asha", "age": 20, "city": "Pune", "skills": ["Python", "SQL"]}
    with open(path("profile.json"), "w", encoding="utf-8") as handle:
        json.dump(profile, handle, indent=4)        # dump writes to a file; dumps returns a string
    show("profile.json")


@question(7, "Read profile.json, show selected values")
def q7():
    if not path("profile.json").exists():
        q6()
    with open(path("profile.json"), "r", encoding="utf-8") as handle:
        profile = json.load(handle)
    print("\nName  :", profile["name"])
    print("City  :", profile["city"])
    print("Skills:", ", ".join(profile["skills"]))


@question(8, "JSON file with three products")
def q8():
    products = [
        {"id": 101, "name": "Pen", "price": 10.5},
        {"id": 102, "name": "Notebook", "price": 55},
        {"id": 103, "name": "Backpack", "price": 799.99},
    ]
    write_json("products.json", products)
    show("products.json")


@question(9, "Load products, print name and price")
def q9():
    if not path("products.json").exists():
        q8()
    print()
    for product in read_json("products.json"):
        print(f"{product['name']:<10} Rs. {product['price']:>8.2f}")


@question(10, "Sort keys in serialized output")
def q10():
    data = {"name": "Asha", "city": "Pune", "age": 20, "email": "a@x.com"}
    print("Default     :", json.dumps(data))
    print("sort_keys   :", json.dumps(data, sort_keys=True))


@question(11, "Non-English text with ensure_ascii=False")
def q11():
    data = {"name": "अंजलि", "city": "東京", "greeting": "مرحبا", "note": "café"}
    print("Default (escaped)      :", json.dumps(data))
    print("ensure_ascii=False     :", json.dumps(data, ensure_ascii=False))
    with open(path("unicode.json"), "w", encoding="utf-8") as handle:   # always save as UTF-8
        json.dump(data, handle, ensure_ascii=False, indent=4)
    print("Saved to unicode.json and read back:", read_json("unicode.json")["name"])


@question(12, "Invalid JSON and JSONDecodeError")
def q12():
    samples = {
        "single quotes": "{'name': 'Asha'}",
        "trailing comma": '{"name": "Asha",}',
        "missing brace": '{"name": "Asha"',
        "empty text": "",
    }
    for label, text in samples.items():
        try:
            json.loads(text)
        except json.JSONDecodeError as err:
            print(f"{label:<15}-> {err.msg} (line {err.lineno}, column {err.colno})")


def new_student_file():
    """Fresh students.json with three records for Q13-Q15."""
    write_json("students.json", STUDENTS[:3])


@question(13, "Add a record to a JSON file")
def q13():
    new_student_file()
    records = read_json("students.json")
    new_id = max(r["id"] for r in records) + 1      # next free id
    records.append({"id": new_id, "name": "Kiran", "age": 23, "marks": 88, "city": "Surat"})
    write_json("students.json", records)
    print(f"Added record with id {new_id}. File now holds {len(read_json('students.json'))} records:")
    for r in read_json("students.json"):
        print("  ", r)


def update_record(records, record_id, **changes):
    """Update the record with this id. Returns True if it was found."""
    for record in records:
        if record["id"] == record_id:
            record.update(changes)
            return True
    return False


@question(14, "Update a record by ID")
def q14():
    new_student_file()
    records = read_json("students.json")
    print("Before:", records[1])
    for target in (2, 99):
        if update_record(records, target, marks=95, city="Jaipur"):
            print(f"Updated id {target}")
        else:
            print(f"No record with id {target}")
    write_json("students.json", records)
    print("After :", read_json("students.json")[1])


def delete_record(records, record_id):
    """Return (new_list, deleted?) with the matching id removed."""
    remaining = [r for r in records if r["id"] != record_id]
    return remaining, len(remaining) != len(records)


@question(15, "Delete a record by ID")
def q15():
    new_student_file()
    records = read_json("students.json")
    print("IDs before:", [r["id"] for r in records])
    for target in (2, 99):
        records, deleted = delete_record(records, target)
        print(f"Delete id {target}:", "done" if deleted else "not found")
    write_json("students.json", records)
    print("IDs after :", [r["id"] for r in read_json("students.json")])


# ======================================================================
#  B - CSV BASICS
# ======================================================================
@question(16, "Write five students with csv.writer()")
def q16():
    make_students_csv()
    show("students.csv")


@question(17, "Read a CSV file with csv.reader()")
def q17():
    make_students_csv()
    with open(path("students.csv"), "r", newline="", encoding="utf-8") as handle:
        for row in csv.reader(handle):
            print(row)            # each row is a list of strings


@question(18, "Skip the header row")
def q18():
    make_students_csv()
    with open(path("students.csv"), "r", newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        header = next(reader)     # consumes the first row
        print("Header:", header)
        for row in reader:
            print(row)


@question(19, "Total of a numeric column")
def q19():
    make_students_csv()
    total = 0
    with open(path("students.csv"), "r", newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        column = header.index("marks")
        for row in reader:
            total += int(row[column])
    print("Total marks:", total)


@question(20, "Average marks")
def q20():
    make_students_csv()
    marks = [int(row["marks"]) for row in read_csv_dicts("students.csv")]
    print("Marks  :", marks)
    print("Average:", round(sum(marks) / len(marks), 2))


@question(21, "Student with the highest marks")
def q21():
    make_students_csv()
    top = max(read_csv_dicts("students.csv"), key=lambda row: int(row["marks"]))
    print(f"Topper: {top['name']} with {top['marks']} marks")


@question(22, "Rows above a marks threshold")
def q22():
    make_students_csv()
    threshold = 80
    print(f"Students with marks above {threshold}:")
    for row in read_csv_dicts("students.csv"):
        if int(row["marks"]) > threshold:
            print(f"  {row['name']:<8}{row['marks']}")


EMPLOYEES = [
    {"emp_id": 1, "name": "Meena", "department": "IT", "salary": 60000},
    {"emp_id": 2, "name": "Rahul", "department": "HR", "salary": 45000},
    {"emp_id": 3, "name": "Sara", "department": "Sales", "salary": 52000},
]


@question(23, "Write dictionaries with DictWriter")
def q23():
    write_csv_dicts("employees.csv", EMPLOYEES)
    show("employees.csv")


@question(24, "Read employees with DictReader")
def q24():
    write_csv_dicts("employees.csv", EMPLOYEES)
    for row in read_csv_dicts("employees.csv"):
        print(f"{row['name']:<8}{row['department']:<8}Rs. {int(row['salary']):,}")


@question(25, "CSV with custom column names")
def q25():
    fields = ["Roll No", "Student Name", "Total Marks"]
    rows = [{"Roll No": s["id"], "Student Name": s["name"], "Total Marks": s["marks"]}
            for s in STUDENTS[:3]]
    write_csv_dicts("custom_columns.csv", rows, fieldnames=fields)
    show("custom_columns.csv", "Custom header written")

    path("no_header.csv").write_text("1,Asha,85\n2,Ravi,72\n", encoding="utf-8")
    print("\nReading a header-less file with our own column names:")
    for row in read_csv_dicts("no_header.csv", fieldnames=["roll", "name", "marks"]):
        print(" ", dict(row))


@question(26, "Read a semicolon-separated file")
def q26():
    path("european.csv").write_text("name;city;marks\nAsha;Pune;85\nRavi;Delhi;72\n", encoding="utf-8")
    for row in read_csv_dicts("european.csv", delimiter=";"):
        print(dict(row))


@question(27, "Write a tab-separated file")
def q27():
    with open(path("students.tsv"), "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(["name", "city", "marks"])
        writer.writerow(["Asha", "Pune", 85])
        writer.writerow(["Ravi", "Delhi", 72])
    print("Raw file (\\t shows the tabs):")
    print(repr(path("students.tsv").read_text(encoding="utf-8")))


@question(28, "A comma inside a field")
def q28():
    with open(path("quoted.csv"), "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["name", "address", "marks"])
        writer.writerow(["Asha", "12 Main Street, Pune", 85])    # the csv module adds quotes
    show("quoted.csv", "Raw file (note the quotes)")
    line = path("quoted.csv").read_text(encoding="utf-8").splitlines()[1]
    print("\nNaive split(',')  :", line.split(","), "<- breaks the address in two")
    with open(path("quoted.csv"), "r", newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    print("csv.reader        :", rows[1], "<- the address stays in one piece")


@question(29, "Missing or invalid numeric values")
def q29():
    path("dirty.csv").write_text(
        "name,marks\nAsha,85\nRavi,\nMeena,abc\nJohn,72\nPriya,N/A\n", encoding="utf-8")
    valid = []
    for line_number, row in enumerate(read_csv_dicts("dirty.csv"), start=2):
        try:
            valid.append(int(row["marks"]))
        except ValueError:
            print(f"  Line {line_number}: skipped {row['name']} (marks {row['marks']!r} is not a number)")
    print("Valid marks:", valid)
    print("Average of valid rows:", round(sum(valid) / len(valid), 2))


def check_headers(name, required):
    """Return the list of required headers that are missing from the file."""
    with open(path(name), "r", newline="", encoding="utf-8") as handle:
        header = next(csv.reader(handle), [])
    return [column for column in required if column not in header]


@question(30, "Validate required headers")
def q30():
    required = ["id", "name", "marks"]
    make_students_csv("good.csv")
    path("bad.csv").write_text("id,name,score\n1,Asha,85\n", encoding="utf-8")
    for filename in ("good.csv", "bad.csv"):
        missing = check_headers(filename, required)
        if missing:
            print(f"{filename}: INVALID - missing column(s): {', '.join(missing)}")
        else:
            print(f"{filename}: valid - all required columns present")


# ======================================================================
#  C - JSON AND CSV TOGETHER
# ======================================================================
@question(31, "CSV file to JSON list of dictionaries")
def q31():
    make_students_csv()
    rows = [dict(row) for row in read_csv_dicts("students.csv")]
    write_json("students_from_csv.json", rows)
    print("Note: every value is a string, because CSV has no data types.")
    show("students_from_csv.json")


@question(32, "JSON list of dictionaries to CSV")
def q32():
    write_json("students_data.json", STUDENTS)
    records = read_json("students_data.json")
    write_csv_dicts("students_from_json.csv", records)     # header comes from the first record's keys
    show("students_from_json.csv")


@question(33, "Convert age and marks to numbers")
def q33():
    make_students_csv()
    records = []
    for row in read_csv_dicts("students.csv"):
        record = dict(row)
        for field in ("age", "marks"):
            record[field] = to_number(row[field])
        records.append(record)
    write_json("students_typed.json", records)
    print("First record:", records[0])
    print("age/marks types:", type(records[0]["age"]).__name__, type(records[0]["marks"]).__name__)
    show("students_typed.json")


@question(34, "Export selected fields from JSON to CSV")
def q34():
    write_json("students_data.json", STUDENTS)
    write_csv_dicts("name_marks.csv", read_json("students_data.json"), fieldnames=["name", "marks"])
    show("name_marks.csv")


@question(35, "Product CSV to JSON summary by category")
def q35():
    products = [
        {"name": "Pen", "category": "Stationery", "price": 10},
        {"name": "Notebook", "category": "Stationery", "price": 50},
        {"name": "Mouse", "category": "Electronics", "price": 500},
        {"name": "Keyboard", "category": "Electronics", "price": 1200},
        {"name": "Backpack", "category": "Accessories", "price": 700},
    ]
    write_csv_dicts("products.csv", products)
    summary = {}
    for row in read_csv_dicts("products.csv"):
        group = summary.setdefault(row["category"], {"count": 0, "total_value": 0, "products": []})
        group["count"] += 1
        group["total_value"] += float(row["price"])
        group["products"].append(row["name"])
    write_json("category_summary.json", summary)
    show("category_summary.json")


@question(36, "JSON students to CSV report with result")
def q36():
    write_json("students_data.json", STUDENTS)
    report = [{"name": s["name"], "marks": s["marks"], "result": "Pass" if s["marks"] >= 40 else "Fail"}
              for s in read_json("students_data.json")]
    write_csv_dicts("result_report.csv", report)
    show("result_report.csv")


@question(37, "Compare two JSON files (added/removed)")
def q37():
    old = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}, {"id": 3, "name": "Meena"}]
    new = [{"id": 1, "name": "Asha"}, {"id": 3, "name": "Meena K"}, {"id": 4, "name": "John"}]
    write_json("old.json", old)
    write_json("new.json", new)
    old_by_id = {r["id"]: r for r in read_json("old.json")}
    new_by_id = {r["id"]: r for r in read_json("new.json")}
    added = [new_by_id[i] for i in new_by_id.keys() - old_by_id.keys()]
    removed = [old_by_id[i] for i in old_by_id.keys() - new_by_id.keys()]
    changed = [(old_by_id[i], new_by_id[i]) for i in old_by_id.keys() & new_by_id.keys()
               if old_by_id[i] != new_by_id[i]]
    print("Added  :", added)
    print("Removed:", removed)
    print("Changed:", changed)


@question(38, "Merge two JSON files without duplicate IDs")
def q38():
    write_json("list_a.json", [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}])
    write_json("list_b.json", [{"id": 2, "name": "Ravi (duplicate)"}, {"id": 3, "name": "Meena"}])
    merged, seen, skipped = [], set(), []
    for filename in ("list_a.json", "list_b.json"):
        for record in read_json(filename):
            if record["id"] in seen:
                skipped.append((filename, record))
            else:
                seen.add(record["id"])
                merged.append(record)
    write_json("merged.json", merged)
    for filename, record in skipped:
        print(f"Skipped duplicate id {record['id']} from {filename}")
    show("merged.json")


@question(39, "CSV to JSON with row count and columns")
def q39():
    make_students_csv()
    with open(path("students.csv"), "r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns = list(reader.fieldnames)
        row_count = sum(1 for _ in reader)
    write_json("students_info.json", {"file": "students.csv", "row_count": row_count, "columns": columns})
    show("students_info.json")


# ---- Student record manager (Q40) ----
MANAGER_FILE = "manager_students.json"


def load_students():
    """Load all students; start empty if the file is missing or damaged."""
    try:
        return read_json(MANAGER_FILE)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: the data file is damaged - starting with an empty list.")
        return []


def save_students(students):
    write_json(MANAGER_FILE, students)


def ask_marks(prompt):
    """Ask until a mark between 0 and 100 is typed."""
    while True:
        try:
            marks = float(input(prompt))
        except ValueError:
            print("  Please type a number.")
            continue
        if 0 <= marks <= 100:
            return int(marks) if marks.is_integer() else marks
        print("  Marks must be between 0 and 100.")


def print_students(students):
    if not students:
        print("No students found.")
        return
    print(f"{'ID':<5}{'Name':<14}{'Marks':<8}")
    for s in students:
        print(f"{s['id']:<5}{s['name']:<14}{s['marks']:<8}")


@question(40, "Student record manager (JSON storage)")
def q40():
    while True:
        print("\n1) Add  2) View all  3) Search  4) Update marks  5) Delete  6) Back")
        choice = input("Choice: ").strip()
        students = load_students()
        if choice == "1":
            name = input("Name: ").strip()
            if not name:
                print("Name is required.")
                continue
            marks = ask_marks("Marks (0-100): ")
            new_id = max((s["id"] for s in students), default=0) + 1
            students.append({"id": new_id, "name": name, "marks": marks})
            save_students(students)
            print(f"Saved with ID {new_id}.")
        elif choice == "2":
            print_students(students)
        elif choice == "3":
            term = input("Search by ID or name: ").strip().lower()
            print_students([s for s in students if term == str(s["id"]) or term in s["name"].lower()])
        elif choice == "4":
            try:
                target = int(input("Student ID: "))
            except ValueError:
                print("ID must be a number.")
                continue
            if update_record(students, target, marks=ask_marks("New marks: ")):
                save_students(students)
                print("Updated.")
            else:
                print("No student with that ID.")
        elif choice == "5":
            try:
                target = int(input("Student ID: "))
            except ValueError:
                print("ID must be a number.")
                continue
            students, deleted = delete_record(students, target)
            if deleted:
                save_students(students)
            print("Deleted." if deleted else "No student with that ID.")
        elif choice == "6":
            break
        else:
            print("Invalid choice.")


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 58)
    print("             Python JSON & CSV Practice")
    print("=" * 58)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")
    print(f"\nFiles are saved in: {WORK}")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")    # so Q11 prints non-English text on Windows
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