"""
files_os_pathlib_shutil.py
--------------------------
50 practice demos on working with the file system.

  A - os basics             (Q1-15)
  B - pathlib basics        (Q16-30)
  C - shutil operations     (Q31-41)
  D - Integrated tasks      (Q42-50)

"""

import argparse
import os
import shutil
import sys
import zipfile
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - os Basics", 1, 15),
    ("B - pathlib Basics", 16, 30),
    ("C - shutil Operations", 31, 41),
    ("D - Integrated Tasks", 42, 50),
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
WORK = Path(__file__).resolve().parent / "fs_practice"

# Sample tree used by many demos: {relative path: size in bytes}
TREE_FILES = {
    "notes.txt": 120,
    "report.txt": 2500,
    "data.csv": 800,
    "image.png": 1500,
    "docs/guide.txt": 4000,
    "docs/manual.pdf": 9000,
    "docs/data/sales.csv": 600,
    "src/main.py": 300,
    "src/helper.py": 200,
    "src/__pycache__/main.cpython-312.pyc": 700,
}


def scratch(name):
    """A fresh, empty folder inside the practice area."""
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    return folder


def fresh_tree(name="demo_tree"):
    """Rebuild the sample project tree and return its path."""
    base = scratch(name)
    for rel, size in TREE_FILES.items():
        target = base / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        label = f"{rel}\n".encode()
        target.write_bytes((label * (size // len(label) + 1))[:size])
    return base


def files_in(base):
    """Sorted list of all files below `base`, as paths relative to it."""
    return sorted(p.relative_to(base) for p in base.rglob("*") if p.is_file())


def print_tree(base, indent=""):
    """Print a folder as an indented tree."""
    for item in sorted(base.iterdir(), key=lambda p: (p.is_file(), p.name.lower())):
        print(f"{indent}{item.name}{'/' if item.is_dir() else ''}")
        if item.is_dir():
            print_tree(item, indent + "    ")


def fmt_size(size):
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.2f} {unit}"
        size /= 1024


def stamp(timestamp):
    return f"{datetime.fromtimestamp(timestamp):%Y-%m-%d %H:%M:%S}"


# ======================================================================
#  A - os BASICS
# ======================================================================
@question(1, "Current working directory: getcwd()")
def q1():
    print(os.getcwd())


@question(2, "List the current directory: listdir()")
def q2():
    entries = os.listdir()
    print(f"{len(entries)} entries in {os.getcwd()}:")
    for entry in entries[:20]:
        print("  ", entry)
    if len(entries) > 20:
        print(f"   ... and {len(entries) - 20} more")


@question(3, "Entries in sorted order")
def q3():
    entries = sorted(os.listdir(), key=str.lower)
    for entry in entries[:20]:
        print("  ", entry)
    if len(entries) > 20:
        print(f"   ... and {len(entries) - 20} more")


@question(4, "Create the folder practice_folder")
def q4():
    folder = WORK / "practice_folder"
    WORK.mkdir(exist_ok=True)
    for attempt in (1, 2):
        try:
            os.mkdir(folder)
            print(f"Attempt {attempt}: created {folder.name}")
        except FileExistsError:
            print(f"Attempt {attempt}: FileExistsError - {folder.name} already exists")
    shutil.rmtree(folder)       # tidy up so the demo can run again


@question(5, "Nested directories with makedirs()")
def q5():
    top = WORK / "levels"
    shutil.rmtree(top, ignore_errors=True)
    nested = top / "level1" / "level2" / "level3"
    os.makedirs(nested, exist_ok=True)         # exist_ok=True means no error if it exists
    os.makedirs(nested, exist_ok=True)         # safe to repeat
    print("Created:", nested.relative_to(WORK))
    print("Exists :", nested.exists())


@question(6, "Does a path exist?")
def q6():
    base = fresh_tree()
    for candidate in (base / "notes.txt", base / "docs", base / "missing.txt"):
        print(f"{str(candidate.relative_to(WORK)):<30} exists: {os.path.exists(candidate)}")


@question(7, "File or directory?")
def q7():
    base = fresh_tree()
    for candidate in (base / "notes.txt", base / "docs", base / "missing.txt"):
        if os.path.isfile(candidate):
            kind = "file"
        elif os.path.isdir(candidate):
            kind = "directory"
        else:
            kind = "does not exist"
        print(f"{candidate.name:<14}-> {kind}")


@question(8, "Rename a text file: os.rename()")
def q8():
    base = fresh_tree()
    old, new = base / "notes.txt", base / "notes_renamed.txt"
    os.rename(old, new)
    print("Before exists:", old.exists())
    print("After  exists:", new.exists(), f"({new.name})")


@question(9, "Remove an empty directory")
def q9():
    base = scratch("rmdir_demo")
    empty, full = base / "empty", base / "full"
    empty.mkdir()
    full.mkdir()
    (full / "file.txt").write_text("content", encoding="utf-8")
    os.rmdir(empty)
    print("Removed empty folder:", not empty.exists())
    try:
        os.rmdir(full)
    except OSError as err:
        print("rmdir on a non-empty folder fails:", err.strerror)


@question(10, "Absolute path of a relative path")
def q10():
    relative = os.path.join("data", "notes.txt")
    print("Relative path :", relative)
    print("Absolute path :", os.path.abspath(relative))
    print("(The file does not have to exist; Python joins it to the current directory.)")


@question(11, "basename() and dirname()")
def q11():
    full = os.path.join(str(WORK), "projects", "report.final.txt")
    print("Full path :", full)
    print("dirname   :", os.path.dirname(full))
    print("basename  :", os.path.basename(full))
    print("split()   :", os.path.split(full))


@question(12, "Filename and extension: splitext()")
def q12():
    for name in ("report.txt", "archive.tar.gz", "README", ".gitignore", "photo.JPG"):
        print(f"{name:<16}-> {os.path.splitext(name)}")


@question(13, "File size in bytes")
def q13():
    base = fresh_tree()
    target = base / "docs" / "manual.pdf"
    print(f"{target.name} is {os.path.getsize(target)} bytes ({fmt_size(os.path.getsize(target))})")


@question(14, "Last modification time")
def q14():
    base = fresh_tree()
    target = base / "report.txt"
    print("Modified:", stamp(os.path.getmtime(target)))
    os.utime(target, (0, 1_700_000_000))       # set an older time to show it changes
    print("After os.utime():", stamp(os.path.getmtime(target)))


@question(15, "Walk a directory tree: os.walk()")
def q15():
    base = fresh_tree()
    for folder, subfolders, files in os.walk(base):
        for name in sorted(files):
            print(os.path.relpath(os.path.join(folder, name), WORK))


# ======================================================================
#  B - pathlib BASICS
# ======================================================================
@question(16, "Create a Path for a project directory")
def q16():
    project = WORK / "my_project"
    print("Path object :", project)
    print("Type        :", type(project).__name__)
    print("Exists      :", project.exists())


@question(17, "Build a path with the / operator")
def q17():
    path = WORK / "my_project" / "src" / "main.py"
    print(path)
    print("Same idea with strings:", Path("my_project") / "src" / "main.py")


@question(18, "Current and home directories")
def q18():
    print("Current directory:", Path.cwd())
    print("Home directory   :", Path.home())


@question(19, "name, stem, suffix and parent")
def q19():
    path = WORK / "docs" / "archive.tar.gz"
    print("Path    :", path)
    print("name    :", path.name)
    print("stem    :", path.stem)
    print("suffix  :", path.suffix)
    print("suffixes:", path.suffixes)
    print("parent  :", path.parent)
    print("parts   :", path.parts[-3:])


@question(20, "mkdir(parents=True, exist_ok=True)")
def q20():
    target = WORK / "a" / "b" / "c"
    shutil.rmtree(WORK / "a", ignore_errors=True)
    target.mkdir(parents=True, exist_ok=True)
    target.mkdir(parents=True, exist_ok=True)      # second call is harmless
    print("Created :", target.relative_to(WORK))
    print("Is dir  :", target.is_dir())


@question(21, "List contents with iterdir()")
def q21():
    base = fresh_tree()
    for item in sorted(base.iterdir()):
        print(f"  {'[dir] ' if item.is_dir() else '[file]'} {item.name}")


@question(22, "Find .txt files with glob()")
def q22():
    base = fresh_tree()
    print("In the top folder only:", sorted(p.name for p in base.glob("*.txt")))
    print("In docs/              :", sorted(p.name for p in (base / "docs").glob("*.txt")))


@question(23, "Find .csv files recursively with rglob()")
def q23():
    base = fresh_tree()
    for found in sorted(base.rglob("*.csv")):
        print(found.relative_to(base))


@question(24, "Read text with read_text()")
def q24():
    base = fresh_tree()
    text = (base / "notes.txt").read_text(encoding="utf-8")
    print(f"{len(text)} characters read. First line: {text.splitlines()[0]!r}")


@question(25, "Write text with write_text()")
def q25():
    base = scratch("write_demo")
    target = base / "hello.txt"
    written = target.write_text("Hello from pathlib!\nSecond line.\n", encoding="utf-8")
    print("Characters written:", written)
    print(target.read_text(encoding="utf-8"))


@question(26, "Copy a binary file: read_bytes()/write_bytes()")
def q26():
    base = scratch("bytes_demo")
    source, copy = base / "data.bin", base / "data_copy.bin"
    source.write_bytes(bytes(range(256)))
    copy.write_bytes(source.read_bytes())          # fine for small files; large files need chunks
    print("Source size:", source.stat().st_size, "| Copy size:", copy.stat().st_size)
    print("Identical  :", source.read_bytes() == copy.read_bytes())


@question(27, "Rename with Path.rename()")
def q27():
    base = fresh_tree()
    old = base / "report.txt"
    new = old.rename(base / "final_report.txt")    # returns the new Path
    print("Old exists:", old.exists())
    print("New path  :", new.relative_to(WORK))


@question(28, "Remove a file with unlink()")
def q28():
    base = fresh_tree()
    target = base / "notes.txt"
    target.unlink()
    print("Deleted:", not target.exists())
    try:
        target.unlink()
    except FileNotFoundError:
        print("Deleting again raises FileNotFoundError")
    target.unlink(missing_ok=True)
    print("unlink(missing_ok=True) ignores a missing file")


@question(29, "File size and modification time: stat()")
def q29():
    base = fresh_tree()
    info = (base / "docs" / "guide.txt").stat()
    print("Size    :", info.st_size, "bytes")
    print("Modified:", stamp(info.st_mtime))
    print("Mode    :", oct(info.st_mode))


@question(30, "is_relative_to()")
def q30():
    base = fresh_tree()
    inside = base / "docs" / "guide.txt"
    outside = Path.home() / "elsewhere.txt"
    print("guide.txt inside demo_tree :", inside.is_relative_to(base))
    print("elsewhere.txt inside it    :", outside.is_relative_to(base))
    print("Relative form              :", inside.relative_to(base))


# ======================================================================
#  C - shutil OPERATIONS
# ======================================================================
def aged_source(folder):
    """Create source.txt dated 1 Jan 2020 so metadata differences are visible."""
    source = folder / "source.txt"
    source.write_text("original content\n", encoding="utf-8")
    old_time = datetime(2020, 1, 1).timestamp()
    os.utime(source, (old_time, old_time))
    return source


@question(31, "shutil.copyfile()")
def q31():
    base = scratch("copyfile_demo")
    source = aged_source(base)
    target = shutil.copyfile(source, base / "copy_file.txt")   # destination must be a file name
    print("Copied to:", Path(target).name)
    print("Content same:", source.read_text() == Path(target).read_text())
    print("Source modified:", stamp(source.stat().st_mtime))
    print("Copy modified  :", stamp(Path(target).stat().st_mtime), "<- new time, metadata not kept")


@question(32, "shutil.copy() and metadata comparison")
def q32():
    base = scratch("copy_demo")
    source = aged_source(base)
    target = Path(shutil.copy(source, base / "copy.txt"))
    print(f"{'':<16}{'source':<22}copy")
    print(f"{'permissions':<16}{oct(source.stat().st_mode):<22}{oct(target.stat().st_mode)}")
    print(f"{'modified':<16}{stamp(source.stat().st_mtime):<22}{stamp(target.stat().st_mtime)}")
    print("copy() keeps the permission bits but not the modification time.")


@question(33, "shutil.copy2() keeps metadata")
def q33():
    base = scratch("copy2_demo")
    source = aged_source(base)
    target = Path(shutil.copy2(source, base / "copy2.txt"))
    print("Source modified:", stamp(source.stat().st_mtime))
    print("Copy modified  :", stamp(target.stat().st_mtime))
    print("Same timestamp :", int(source.stat().st_mtime) == int(target.stat().st_mtime))


@question(34, "Copy an entire directory tree")
def q34():
    source = fresh_tree()
    target = WORK / "tree_copy"
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source, target)
    print("Files in source:", len(files_in(source)), "| files in copy:", len(files_in(target)))
    print_tree(target)


@question(35, "Copy a tree, ignoring __pycache__")
def q35():
    source = fresh_tree()
    target = WORK / "tree_clean_copy"
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    print("Files in source:", len(files_in(source)), "| files in copy:", len(files_in(target)))
    print("Copy contains __pycache__:", any("__pycache__" in str(p) for p in files_in(target)))


@question(36, "Move a file into an archive folder")
def q36():
    base = fresh_tree()
    archive = base / "archive"
    archive.mkdir(exist_ok=True)
    moved = shutil.move(str(base / "report.txt"), str(archive))
    print("Moved to :", Path(moved).relative_to(base))
    print("Original still there:", (base / "report.txt").exists())


@question(37, "Move a directory elsewhere")
def q37():
    base = fresh_tree()
    destination = scratch("moved_here")
    new_location = shutil.move(str(base / "docs"), str(destination))
    print("New location  :", Path(new_location).relative_to(WORK))
    print("Old folder gone:", not (base / "docs").exists())
    print("Files that moved:", [str(p) for p in files_in(Path(new_location))])


def safe_delete(target, root=WORK):
    """Delete a folder only if it sits inside `root` and is named temp_*."""
    target, root = Path(target).resolve(), Path(root).resolve()
    if target == root or not target.is_relative_to(root):
        return False, "refused: outside the practice folder"
    if not target.name.startswith("temp_"):
        return False, "refused: folder name does not start with 'temp_'"
    if not target.is_dir():
        return False, "refused: not a directory"
    shutil.rmtree(target)
    return True, "deleted"


@question(38, "Delete a temp tree after verifying its path")
def q38():
    temp = fresh_tree("temp_build")
    keep = fresh_tree("important_data")
    for label, target in (("Home folder", Path.home()), ("Practice root", WORK),
                          ("important_data", keep), ("temp_build", temp)):
        done, message = safe_delete(target)
        print(f"{label:<15}-> {message}")
    print("temp_build exists now:", temp.exists())


@question(39, "Disk usage: total, used, free")
def q39():
    usage = shutil.disk_usage(Path.cwd())
    print("Total:", fmt_size(usage.total))
    print("Used :", fmt_size(usage.used), f"({usage.used / usage.total:.0%})")
    print("Free :", fmt_size(usage.free))


@question(40, "Create a ZIP archive")
def q40():
    fresh_tree()
    zip_path = shutil.make_archive(str(WORK / "demo_backup"), "zip", root_dir=WORK, base_dir="demo_tree")
    print("Archive:", Path(zip_path).name, "-", fmt_size(Path(zip_path).stat().st_size))
    with zipfile.ZipFile(zip_path) as archive:
        names = [n for n in archive.namelist() if not n.endswith("/")]
        print(f"Contains {len(names)} files, for example:")
        for name in names[:4]:
            print("  ", name)


@question(41, "Extract the ZIP into a new directory")
def q41():
    fresh_tree()
    zip_path = shutil.make_archive(str(WORK / "demo_backup"), "zip", root_dir=WORK, base_dir="demo_tree")
    target = WORK / "extracted"
    shutil.rmtree(target, ignore_errors=True)
    shutil.unpack_archive(zip_path, extract_dir=target)
    print("Extracted into:", target.name)
    print("Same files as the original:", files_in(target / "demo_tree") == files_in(WORK / "demo_tree"))
    print_tree(target)


# ======================================================================
#  D - INTEGRATED TASKS
# ======================================================================
@question(42, "List files grouped by extension")
def q42():
    base = fresh_tree()
    groups = defaultdict(list)
    for file in files_in(base):
        groups[file.suffix.lower() or "(no extension)"].append(str(file))
    for extension in sorted(groups):
        print(f"{extension}  ({len(groups[extension])} file{'s' if len(groups[extension]) != 1 else ''})")
        for name in groups[extension]:
            print("    ", name)


@question(43, "Files larger than a given size")
def q43():
    base = fresh_tree()
    text = input("Minimum size in bytes (Enter = 1000): ").strip()
    try:
        limit = int(text) if text else 1000
    except ValueError:
        print("Not a whole number, using 1000.")
        limit = 1000
    big = [(p, (base / p).stat().st_size) for p in files_in(base) if (base / p).stat().st_size > limit]
    print(f"Files larger than {limit} bytes: {len(big)}")
    for file, size in sorted(big, key=lambda pair: -pair[1]):
        print(f"  {str(file):<28}{size:>7} bytes")


@question(44, "Organize files into folders by extension")
def q44():
    base = scratch("by_extension")
    for name in ("a.txt", "b.txt", "photo.png", "data.csv", "script.py", "README"):
        (base / name).write_text(f"content of {name}", encoding="utf-8")
    print("Before:", sorted(p.name for p in base.iterdir()))
    for file in [p for p in base.iterdir() if p.is_file()]:
        folder = base / (file.suffix.lstrip(".").lower() or "no_extension")
        folder.mkdir(exist_ok=True)
        shutil.move(str(file), str(folder / file.name))
    print("After :")
    print_tree(base)


@question(45, "Backup copy of a folder")
def q45():
    source = fresh_tree()
    backup = WORK / f"{source.name}_backup_{datetime.now():%Y%m%d_%H%M%S}"
    shutil.copytree(source, backup)
    print("Backup created:", backup.name)
    print("Files in source:", len(files_in(source)), "| files in backup:", len(files_in(backup)))
    print("Identical lists:", files_in(source) == files_in(backup))


@question(46, "Text report of all file paths and sizes")
def q46():
    base = fresh_tree()
    report = WORK / "file_report.txt"
    total = 0
    with open(report, "w", encoding="utf-8") as handle:
        handle.write(f"File report for {base.name} - {datetime.now():%Y-%m-%d %H:%M}\n")
        handle.write("=" * 52 + "\n")
        for file in files_in(base):
            size = (base / file).stat().st_size
            total += size
            handle.write(f"{str(file):<36}{size:>10} bytes\n")
        handle.write("=" * 52 + "\n")
        handle.write(f"{len(files_in(base))} files, {total} bytes in total ({fmt_size(total)})\n")
    print(report.read_text(encoding="utf-8"))


@question(47, "Five largest files in a tree")
def q47():
    base = fresh_tree()
    ranked = sorted(((p.stat().st_size, p) for p in base.rglob("*") if p.is_file()), reverse=True)
    for position, (size, file) in enumerate(ranked[:5], start=1):
        print(f"{position}. {str(file.relative_to(base)):<28}{size:>7} bytes")


@question(48, "Directory from an environment variable")
def q48():
    variable = "PRACTICE_DIR"
    default = WORK / "default_folder"
    os.environ.pop(variable, None)
    chosen = Path(os.environ.get(variable, default))
    print(f"{variable} not set  -> using default: {chosen.name}")

    os.environ[variable] = str(WORK / "from_environment")      # set only for this running program
    chosen = Path(os.environ.get(variable, default))
    print(f"{variable} set      -> using: {chosen.name}")
    chosen.mkdir(parents=True, exist_ok=True)
    print("Folder ready:", chosen.is_dir())
    os.environ.pop(variable, None)
    print('\nSet it in PowerShell with:  $env:PRACTICE_DIR = "C:\\data"   (current session only)')


# ---- Project structure creator (Q49) ----
PROJECT_TYPES = {
    "basic": ["docs/", "README.md"],
    "python": ["src/{name}/__init__.py", "src/{name}/main.py", "tests/test_main.py",
               "README.md", "requirements.txt", ".gitignore"],
    "data": ["data/raw/", "data/processed/", "notebooks/", "reports/", "README.md"],
}


def create_project(base, name, kind):
    """Create the folder structure; return the list of created paths."""
    root = Path(base) / name
    if root.exists():
        raise FileExistsError(f"{root} already exists")
    created = []
    for item in PROJECT_TYPES[kind]:
        item = item.format(name=name)
        target = root / item
        if item.endswith("/"):
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(f"# {name}\n" if item == "README.md" else "", encoding="utf-8")
        created.append(str(target.relative_to(base)))
    return created


def build_parser():
    parser = argparse.ArgumentParser(description="Create a project folder structure.")
    parser.add_argument("name", help="project name")
    parser.add_argument("--type", choices=PROJECT_TYPES, default="basic", help="structure to create")
    parser.add_argument("--path", default=".", help="where to create it (default: current folder)")
    return parser


def project_cli(argv):
    args = build_parser().parse_args(argv)
    try:
        created = create_project(args.path, args.name, args.type)
    except FileExistsError as err:
        print("Error:", err)
        return 1
    print(f"Created {args.type} project '{args.name}':")
    for item in created:
        print("  ", item)
    return 0


@question(49, "Command-line project structure builder")
def q49():
    base = scratch("projects")
    for argv in (["shop_app", "--type", "python", "--path", str(base)],
                 ["shop_app", "--type", "python", "--path", str(base)],
                 ["sales_study", "--type", "data", "--path", str(base)]):
        print("$ python files_os_pathlib_shutil.py", " ".join(Path(a).name if a == str(base) else a for a in argv))
        project_cli(argv)
        print()
    print_tree(base)


# ---- File organizer (Q50) ----
CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif"},
    "Documents": {".txt", ".pdf", ".docx", ".md"},
    "Data": {".csv", ".json", ".xlsx"},
    "Code": {".py", ".js", ".html"},
}


def category_of(file):
    for category, extensions in CATEGORIES.items():
        if file.suffix.lower() in extensions:
            return category
    return "Others"


def unique_path(target):
    """report.txt -> report_1.txt -> report_2.txt ... until the name is free."""
    if not target.exists():
        return target
    counter = 1
    while True:
        candidate = target.with_name(f"{target.stem}_{counter}{target.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def organize(folder, backup=True, dry_run=False):
    """Sort loose files into category folders. Returns a list of (source, destination)."""
    folder = Path(folder)
    if backup and not dry_run:
        copy = folder.with_name(f"{folder.name}_backup_{datetime.now():%Y%m%d_%H%M%S}")
        shutil.copytree(folder, copy)
        print("Backup created:", copy.name)
    moves = []
    for file in sorted(p for p in folder.iterdir() if p.is_file()):
        destination_folder = folder / category_of(file)
        destination = unique_path(destination_folder / file.name)
        if not dry_run:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))
        moves.append((file, destination))
    return moves


@question(50, "Automated file organizer with backup")
def q50():
    folder = scratch("messy_folder")
    for name in ("photo.png", "holiday.JPG", "report.txt", "notes.txt", "data.csv",
                 "script.py", "setup.exe", "README"):
        (folder / name).write_text(f"content of {name}", encoding="utf-8")
    (folder / "Documents").mkdir()
    (folder / "Documents" / "report.txt").write_text("an older report", encoding="utf-8")
    for old in WORK.glob("messy_folder_backup_*"):
        shutil.rmtree(old, ignore_errors=True)

    print("Before:")
    print_tree(folder)
    print("\nDry run (nothing is moved):")
    for source, destination in organize(folder, dry_run=True):
        print(f"  {source.name:<14}-> {destination.relative_to(folder)}")

    print("\nReal run:")
    for source, destination in organize(folder, backup=True):
        note = "  (renamed: name was taken)" if destination.name != source.name else ""
        print(f"  {source.name:<14}-> {destination.relative_to(folder)}{note}")
    print("\nAfter:")
    print_tree(folder)


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 58)
    print("        Python File System Practice (os / pathlib / shutil)")
    print("=" * 58)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * len(section_name))
        for number in range(start, end + 1):
            print(f"  {number:>2}. {QUESTIONS[number][0]}")
    print(f"\nPractice files live in: {WORK}")


def main():
    if len(sys.argv) > 1:                  # used as a real command-line tool (Q49)
        sys.exit(project_cli(sys.argv[1:]))
    show_menu()
    while True:
        choice = input("\nQuestion number (m = menu, c = delete practice folder, 0 = exit): ").strip().lower()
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