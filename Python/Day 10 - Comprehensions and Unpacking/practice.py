# dict_practice.py - 54 dictionary exercises in one program

# ---------- Level 1 ----------
def q1():
    d = {"name": "Asha", "age": 20, "city": "Mumbai", "course": "BCA"}
    for v in d.values():
        print(v)

def q2():
    d = {}
    d["a"] = 1; d["b"] = 2; d["c"] = 3; d["d"] = 4; d["e"] = 5
    print(d)

def q3():
    d = dict(name="Ravi", age=21, city="Delhi")
    print(d)

def q4():
    subjects = ["Math", "Physics", "Chemistry"]
    marks = [90, 85, 88]
    print(dict(zip(subjects, marks)))

def q5():
    print({1: "one", 2: "two", 3: "three"})

def q6():
    d = {"a": 1, "a": 2}
    print(d, "-> the last value wins; duplicate keys are not kept")

def q7():
    d = {"name": "Asha", "age": 20}
    print("name" in d, "city" in d)

def q8():
    d = {"name": "Asha", "age": 20}
    print(20 in d.values(), "Delhi" in d.values())

def q9():
    d = {"a": 1, "b": 2, "c": 3}
    print("Entries:", len(d))

def q10():
    d = {"name": "Asha", "skills": ["Python", "SQL"],
         "address": {"city": "Pune", "pin": 411001}}
    print(d)

# ---------- Level 2 ----------
def q11():
    d = {"name": "Asha", "age": 20}
    print(d["name"])

def q12():
    d = {"name": "Asha"}
    print(d.get("age"))

def q13():
    d = {"name": "Asha"}
    print(d.get("age", "Not Available"))

def q14():
    d = {"name": "Asha"}
    d["city"] = "Pune"
    print(d)

def q15():
    d = {"name": "Asha", "age": 20}
    d["age"] = 21
    print(d)

def q16():
    d = {"name": "Asha", "age": 20, "city": "Pune", "course": "BCA"}
    d.update({"age": 22, "city": "Delhi", "course": "MCA"})
    print(d)

def q17():
    a = {"x": 1, "y": 2}
    b = {"y": 20, "z": 30}
    a.update(b)
    print(a)

def q18():
    d = {"a": 1, "b": 2, "c": 3}
    del d["b"]
    print(d)

def q19():
    d = {"a": 1, "b": 2}
    v = d.pop("a")
    print("Removed:", v, "Remaining:", d)

def q20():
    d = {"a": 1}
    print(d.pop("zzz", "Key not found"))

def q21():
    d = {"a": 1, "b": 2, "c": 3}
    print("Removed:", d.popitem(), "Remaining:", d)

def q22():
    d = {"a": 1, "b": 2}
    d.clear()
    print(d)

# ---------- Level 3 ----------
def q23():
    d = {"a": 1, "b": 2, "c": 3}
    print(list(d.keys()))

def q24():
    d = {"a": 1, "b": 2, "c": 3}
    print(list(d.values()))

def q25():
    d = {"a": 1, "b": 2, "c": 3}
    print(list(d.items()))

def q26():
    d = {"a": 1, "b": 2, "c": 3}
    for k, v in d.items():
        print(k, "->", v)

def q27():
    d = {"Math": 90, "Physics": 80, "Chem": 70}
    print("Sum:", sum(d.values()))

def q28():
    d = {"Math": 90, "Physics": 80, "Chem": 70}
    print("Average:", sum(d.values()) / len(d))

def q29():
    d = {"a": 1}
    d.setdefault("b", 0)
    d.setdefault("a", 100)  # existing key is unchanged
    print(d)

def q30():
    pairs = [("Ravi", "HR"), ("Asha", "IT"), ("Meena", "HR"), ("John", "IT")]
    groups = {}
    for name, dept in pairs:
        groups.setdefault(dept, []).append(name)
    print(groups)

def q31():
    a = {"x": 1, "y": 2}
    b = a.copy()
    b["x"] = 99
    print("Original:", a, "Copy:", b)

def q32():
    subs = ["Math", "Physics", "Chem", "Bio", "English"]
    print(dict.fromkeys(subs, 0))

def q33():
    print({k: [] for k in ["a", "b", "c"]})

def q34():
    words = ["apple", "banana", "kiwi"]
    print({w: len(w) for w in words})

# ---------- Level 4 ----------
def _students():
    return {
        101: {"name": "Asha", "marks": {"Math": 90, "Physics": 80}},
        102: {"name": "Ravi", "marks": {"Math": 70, "Physics": 85}},
        103: {"name": "Meena", "marks": {"Math": 95, "Physics": 92}},
    }

def q35():
    print(_students())

def q36():
    print(_students()[102]["name"])

def q37():
    s = _students()
    s[101]["marks"]["Math"] = 99
    print(s[101])

def q38():
    s = _students()
    s[101]["marks"]["Chemistry"] = 88
    print(s[101])

def q39():
    for sid, info in _students().items():
        print("ID:", sid, "| Name:", info["name"], "| Marks:", info["marks"])

def q40():
    for sid, info in _students().items():
        print(info["name"], "total =", sum(info["marks"].values()))

def q41():
    s = _students()
    best = max(s, key=lambda k: sum(s[k]["marks"].values()))
    print("Topper:", s[best]["name"], "Total:", sum(s[best]["marks"].values()))

def q42():
    s = _students()
    print(s.get(999, {}).get("name", "Student not found"))
    print(s.get(101, {}).get("name", "Student not found"))

def q43():
    s = _students()
    del s[101]["marks"]
    print(s[101])

def q44():
    s = _students()
    del s[102]
    print(s)

# ---------- Level 5 ----------
def q45():
    reg = {}
    while True:
        print("\n1.Add 2.Search 3.Display 4.Update 5.Back")
        c = input("Choice: ").strip()
        if c == "1":
            r = input("Roll: ")
            reg[r] = {"name": input("Name: "), "marks": float(input("Marks: "))}
            print("Added.")
        elif c == "2":
            r = input("Roll: ")
            print(reg.get(r, "Not found"))
        elif c == "3":
            if not reg: print("No records.")
            for r, i in reg.items():
                print(r, i)
        elif c == "4":
            r = input("Roll: ")
            if r in reg:
                reg[r]["marks"] = float(input("New marks: "))
                print("Updated.")
            else:
                print("Not found")
        elif c == "5":
            break
        else:
            print("Invalid choice.")

def _grade(avg):
    if avg >= 90: return "A+"
    if avg >= 80: return "A"
    if avg >= 70: return "B"
    if avg >= 60: return "C"
    if avg >= 40: return "D"
    return "F"

def q46():
    students = {
        "Asha": {"Math": 90, "Physics": 85, "Chem": 92},
        "Ravi": {"Math": 55, "Physics": 60, "Chem": 48},
    }
    for n, m in students.items():
        t = sum(m.values()); a = t / len(m)
        print(f"{n}: total={t}, average={a:.2f}, grade={_grade(a)}")

def q47():
    s = "the cat and the hat and the bat"
    f = {}
    for w in s.split():
        f[w] = f.get(w, 0) + 1
    print(f)

def q48():
    p = "to be or not to be that is the question to ponder"
    f = {}
    for w in p.lower().split():
        f[w] = f.get(w, 0) + 1
    w = max(f, key=f.get)
    print("Most frequent:", w, "(", f[w], "times )")

def q49():
    s = "hello world"
    f = {}
    for ch in s:
        f[ch] = f.get(ch, 0) + 1
    print(f)

def q50():
    inv = {"pen": 50, "book": 20}
    while True:
        print("\nStock:", inv)
        print("1.Add stock 2.Update qty 3.Remove 4.Back")
        c = input("Choice: ").strip()
        if c == "1":
            p = input("Product: ")
            inv[p] = inv.get(p, 0) + int(input("Qty to add: "))
        elif c == "2":
            p = input("Product: ")
            if p in inv: inv[p] = int(input("New qty: "))
            else: print("Not found")
        elif c == "3":
            print("Removed" if inv.pop(input("Product: "), None) is not None else "Not found")
        elif c == "4":
            break
        else:
            print("Invalid choice.")

def q51():
    pb = {}
    while True:
        print("\n1.Add 2.Search 3.Update 4.Delete 5.Show 6.Back")
        c = input("Choice: ").strip()
        if c == "1":
            pb[input("Name: ")] = input("Phone: ")
        elif c == "2":
            n = input("Name: "); print(pb.get(n, "Not found"))
        elif c == "3":
            n = input("Name: ")
            if n in pb: pb[n] = input("New phone: ")
            else: print("Not found")
        elif c == "4":
            print("Deleted" if pb.pop(input("Name: "), None) else "Not found")
        elif c == "5":
            print(pb)
        elif c == "6":
            break
        else:
            print("Invalid choice.")

def q52():
    emps = [("Asha", "IT"), ("Ravi", "HR"), ("Meena", "IT"), ("John", "Sales")]
    g = {}
    for n, d in emps:
        g.setdefault(d, []).append(n)
    for d, names in g.items():
        print(d, ":", names)

def q53():
    cart = {"pen": (10, 5), "book": (150, 2), "bag": (700, 1)}  # price, qty
    total = 0
    for item, (price, qty) in cart.items():
        print(f"{item}: {price} x {qty} = {price * qty}")
        total += price * qty
    print("Cart total:", total)

def q54():
    a = {"x": 1, "y": 2, "z": 3}
    b = {"y": 2, "z": 99, "w": 5}
    print("Common keys:", set(a) & set(b))
    print("Only in A:", set(a) - set(b))
    print("Only in B:", set(b) - set(a))
    print("Different values:", {k: (a[k], b[k]) for k in set(a) & set(b) if a[k] != b[k]})

# ---------- Menu ----------
QUESTIONS = {
    1: "Dictionary with name, age, city, course", 2: "Empty dict, add 5 pairs",
    3: "dict() constructor", 4: "Dict from two lists", 5: "Integer keys",
    6: "Duplicate key in literal", 7: "Key exists?", 8: "Value exists?",
    9: "Number of entries", 10: "List and nested dict values",
    11: "Square brackets access", 12: "get() missing key", 13: "get() default",
    14: "Add pair", 15: "Update value", 16: "update() three entries",
    17: "Merge with update()", 18: "del key", 19: "pop() with return",
    20: "pop() with default", 21: "popitem()", 22: "clear()",
    23: "keys()", 24: "values()", 25: "items()", 26: "Iterate key/value",
    27: "Sum of values", 28: "Average of values", 29: "setdefault()",
    30: "setdefault() group by dept", 31: "Shallow copy", 32: "fromkeys()",
    33: "Comprehension of empty lists", 34: "Word -> length",
    35: "Nested dict of 3 students", 36: "Name of ID 102",
    37: "Update nested marks", 38: "Add subject", 39: "Print all students",
    40: "Total marks each", 41: "Highest total", 42: "Safe nested access",
    43: "Delete inner field", 44: "Delete student record",
    45: "Student Marks Register (menu)", 46: "Result Calculator",
    47: "Word frequency", 48: "Most frequent word", 49: "Character frequency",
    50: "Inventory Manager (menu)", 51: "Phone Book (menu)",
    52: "Department grouping", 53: "Shopping cart", 54: "Two-dict comparison",
}

def main():
    while True:
        print("\n=== Python Dictionary Practice ===")
        for n, t in QUESTIONS.items():
            print(f"{n:>2}. {t}")
        try:
            n = int(input("\nEnter question number (0 to exit): "))
        except ValueError:
            print("Please enter a number."); continue
        if n == 0:
            print("Goodbye!"); break
        fn = globals().get(f"q{n}")
        if n in QUESTIONS and fn:
            print(f"\n--- Q{n}: {QUESTIONS[n]} ---")
            fn()
        else:
            print("Choose a number between 1 and 54.")

if __name__ == "__main__":
    main()