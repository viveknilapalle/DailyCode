# Day 19 — `os`, `pathlib`, and `shutil`

## 1. Introduction

Python programs often need to manage files and folders, not just their contents. Common tasks include finding the current working directory, building paths, listing files, creating folders, checking file information, copying backups, moving files, and creating archives.

Python provides three standard-library modules for these tasks:

```python
import os
from pathlib import Path
import shutil
```

| Module | Main purpose |
|---|---|
| `os` | Operating-system interaction, environment variables, directory operations, and path utilities |
| `pathlib` | Object-oriented, readable path construction and filesystem operations |
| `shutil` | Higher-level copying, moving, deleting directory trees, and archive operations |

They overlap in some areas. `pathlib` is often convenient for modern path handling, `os` remains useful for OS features, and `shutil` provides higher-level file operations.

## 2. File paths and directory structure

A **path** identifies the location of a file or directory.

Example:

```text
project/
├── main.py
├── data/
│   ├── students.csv
│   └── students.json
└── reports/
    └── summary.txt
```

Examples of paths:

```text
data/students.csv
reports/summary.txt
```

### 2.1 Absolute and relative paths

An **absolute path** describes a location from the filesystem root.

Windows example:

```text
C:\Users\Student\Documents\project\data\students.csv
```

Linux/macOS example:

```text
/home/student/project/data/students.csv
```

A **relative path** is interpreted from the current working directory:

```python
"data/students.csv"
```

The same relative path may point to different locations if the working directory changes.

### 2.2 Current working directory

The current working directory (CWD) is the directory from which the process is operating. It is not necessarily the directory containing the Python script.

Using `os`:

```python
import os
print(os.getcwd())
```

Using `pathlib`:

```python
from pathlib import Path
print(Path.cwd())
```

### 2.3 Change the working directory

```python
import os

os.chdir("D:/PythonProjects")
print(os.getcwd())
```

`os.chdir(path)` changes the working directory of the current process. It returns `None` and raises an exception if the path cannot be used as a directory.

Changing the working directory can make relative paths harder to reason about. Prefer paths constructed from a known project location when possible.

## 3. The `os` module

The `os` module provides functions for interacting with operating-system features:

```python
import os
```

It includes tools for:
- Current working directory and directory changes.
- Listing, creating, and removing directories.
- Renaming files and directories.
- Environment variables.
- Path operations through `os.path`.
- Traversing directory trees.

## 4. Common `os` functions

### 4.1 `os.getcwd()`

Returns the current working directory as a string.

```python
import os

current_directory = os.getcwd()
print(current_directory)
```

**Arguments:** None.  
**Returns:** Current working directory as `str`.

### 4.2 `os.chdir(path)`

Changes the current working directory.

```python
import os

os.chdir("D:/PythonProjects")
print(os.getcwd())
```

**Argument:** `path` — directory path.  
**Returns:** `None`.

### 4.3 `os.listdir(path=".")`

Returns the names of entries in a directory.

```python
import os

items = os.listdir(".")
print(items)

for item in os.listdir("data"):
    print(item)
```

**Argument:** `path` — directory to inspect; defaults to the current directory.  
**Returns:** A list of entry names, not full paths.

The order is not guaranteed. Use `sorted()` if predictable ordering is needed:

```python
for item in sorted(os.listdir(".")):
    print(item)
```

### 4.4 `os.mkdir(path, mode=0o777, *, dir_fd=None)`

Creates one directory.

```python
import os
os.mkdir("reports")
```

It creates only the final directory; its parent must already exist. If the directory already exists, it normally raises `FileExistsError`.

### 4.5 `os.makedirs(name, mode=0o777, exist_ok=False)`

Creates a directory and any missing parent directories.

```python
import os

os.makedirs("project/data/raw")
os.makedirs("project/data/processed", exist_ok=True)
```

- `exist_ok=False` is the default.
- With `exist_ok=True`, an existing directory does not cause an error.
- Other problems, such as a path component being a file, can still raise errors.

### 4.6 `os.rmdir(path)`

Removes an empty directory.

```python
import os
os.rmdir("empty_folder")
```

It does not remove a directory containing files or subdirectories.

### 4.7 `os.remove(path)`

Removes a file.

```python
import os
os.remove("old_report.txt")
```

It does not remove a directory.

### 4.8 `os.rename(src, dst)`

Renames a file or directory.

```python
import os
os.rename("old_name.txt", "new_name.txt")
```

The operation may fail if the source does not exist or the destination cannot be used.

### 4.9 `os.replace(src, dst)`

Renames a path and replaces the destination when permitted.

```python
import os
os.replace("temporary.txt", "final.txt")
```

It can fail due to permissions, filesystem boundaries, or other operating-system restrictions.

### 4.10 `os.walk(top, topdown=True, onerror=None, followlinks=False)`

Traverses a directory tree.

```python
import os

for root, directories, files in os.walk("."):
    print("Current folder:", root)
    print("Subfolders:", directories)
    print("Files:", files)
```

For each directory, it yields:

```python
(root, directories, files)
```

- `root`: current directory path.
- `directories`: subdirectory names.
- `files`: file names.

Display every file path:

```python
import os

for root, directories, files in os.walk("project"):
    for filename in files:
        full_path = os.path.join(root, filename)
        print(full_path)
```

`os.walk()` is useful for inventory reports and recursive processing. Be careful when following symbolic links because directory structures can contain cycles.

## 5. The `os.path` module

`os.path` contains functions for manipulating path strings in a platform-aware way.

### 5.1 `os.path.join()`

Combines path components using the correct separator for the operating system.

```python
import os

file_path = os.path.join("project", "data", "students.csv")
print(file_path)
```

This is preferable to manually joining path pieces with `/` or `\`. If a later component is absolute, it can replace earlier components; do not pass untrusted absolute components when you intend to keep a path inside a particular directory.

### 5.2 `os.path.exists(path)`

Checks whether a path exists.

```python
import os

if os.path.exists("students.csv"):
    print("Path exists")
else:
    print("Path does not exist")
```

Returns `True` or `False`. It checks for a file or directory. A check followed by a later operation can be subject to race conditions, so handle operation errors too.

### 5.3 `os.path.isfile(path)` and `os.path.isdir(path)`

```python
import os

print(os.path.isfile("students.csv"))
print(os.path.isdir("data"))
```

Both return Boolean values.

### 5.4 `os.path.basename(path)`

Returns the final component of a path.

```python
import os

path = "project/data/students.csv"
print(os.path.basename(path))  # students.csv
```

### 5.5 `os.path.dirname(path)`

Returns the directory portion of a path.

```python
import os

path = "project/data/students.csv"
print(os.path.dirname(path))  # project/data
```

### 5.6 `os.path.splitext(path)`

Splits a path into the portion before the final extension and the extension.

```python
import os

name, extension = os.path.splitext("report.final.csv")
print(name)       # report.final
print(extension)  # .csv
```

### 5.7 `os.path.abspath(path)`

Returns an absolute path representation relative to the current working directory.

```python
import os
print(os.path.abspath("data/students.csv"))
```

It does not necessarily resolve symbolic links or verify that the path exists.

### 5.8 `os.path.getsize(path)`

Returns file size in bytes.

```python
import os

size = os.path.getsize("students.csv")
print("Size:", size, "bytes")
```

### 5.9 `os.path.getmtime(path)`

Returns the last modification time as a timestamp.

```python
import os
from datetime import datetime

timestamp = os.path.getmtime("students.csv")
print(datetime.fromtimestamp(timestamp))
```

The timestamp is expressed in seconds since the epoch.

## 6. Environment variables with `os`

Environment variables are named values supplied by the operating system or process environment. They are commonly used for configuration.

### 6.1 `os.environ`

`os.environ` behaves like a mapping of environment variable names to values.

```python
import os

for key, value in os.environ.items():
    print(key, value)
```

Avoid printing all environment variables in shared logs because they may contain secrets.

### 6.2 `os.getenv(key, default=None)`

Reads an environment variable.

```python
import os

username = os.getenv("USERNAME")
app_mode = os.getenv("APP_MODE", "development")

print(username)
print(app_mode)
```

- `key`: variable name.
- `default`: value returned if the variable is not set.
- Returns a string value or the default.

`USERNAME` is commonly available on Windows; on many Linux/macOS systems, `USER` may be used.

### 6.3 Set an environment variable for the current process

```python
import os

os.environ["APP_MODE"] = "testing"
print(os.getenv("APP_MODE"))
```

This does not permanently configure the operating system. The change normally lasts only for the current process and its child processes.

### 6.4 `os.getenv()` vs `os.environ[]`

- `os.getenv()` returns a default when the variable is absent.
- `os.environ["APP_MODE"]` raises `KeyError` if it is absent.
- `os.environ.get("APP_MODE")` also supports a default.

Do not hard-code passwords or API keys in source code. Use environment variables or a secrets-management solution, and avoid exposing values in logs or version control.

## 7. The `pathlib` module

`pathlib` provides an object-oriented approach to filesystem paths.

```python
from pathlib import Path
```

Instead of treating a path only as a string, `Path` represents it as an object with useful properties and methods.

```python
from pathlib import Path

file_path = Path("project") / "data" / "students.csv"

print(file_path)
print(type(file_path))
```

The `/` operator joins path components. `Path` selects path behavior appropriate for the current platform.

## 8. Creating and inspecting paths with `Path`

### 8.1 `Path.cwd()` and `Path.home()`

```python
from pathlib import Path

print(Path.cwd())   # Current working directory
print(Path.home())  # Current user's home directory
```

Both return `Path` objects.

### 8.2 Constructing paths

```python
from pathlib import Path

project = Path("project")
data_folder = project / "data"
csv_file = data_folder / "students.csv"

print(csv_file)
```

### 8.3 `Path.exists()`, `Path.is_file()`, and `Path.is_dir()`

```python
from pathlib import Path

path = Path("students.csv")

print(path.exists())
print(path.is_file())
print(path.is_dir())
```

Each returns a Boolean.

### 8.4 Useful path properties

```python
from pathlib import Path

path = Path("project/data/students.csv")

print(path.name)       # students.csv
print(path.stem)       # students
print(path.suffix)     # .csv
print(path.parent)     # project/data
print(path.parts)      # Individual path components
```

| Property | Meaning |
|---|---|
| `.name` | Final path component |
| `.stem` | Final component without its final suffix |
| `.suffix` | Final extension, including the dot |
| `.suffixes` | List of suffixes |
| `.parent` | Parent path |
| `.parents` | Sequence of ancestor paths |
| `.parts` | Path components |

For `archive.tar.gz`, `.suffix` is `.gz` and `.suffixes` contains `.tar` and `.gz`.

### 8.5 `Path.resolve()`

Returns an absolute, resolved path.

```python
from pathlib import Path

print(Path("data/students.csv").resolve())
```

Resolution can involve filesystem access and symbolic-link resolution.

### 8.6 `Path.absolute()`

Returns an absolute path without the same full resolution behavior as `resolve()`.

```python
from pathlib import Path

print(Path("data/students.csv").absolute())
```

Use `resolve()` when you specifically need a resolved absolute path.

## 9. Creating directories with `pathlib`

### 9.1 `Path.mkdir()`

Creates a directory.

```python
from pathlib import Path

Path("reports").mkdir()
```

Common signature:

```python
Path.mkdir(mode=0o777, parents=False, exist_ok=False)
```

- `mode`: permission bits, subject to operating-system rules and process umask.
- `parents`: if `True`, create missing parent directories.
- `exist_ok`: if `True`, do not raise an error when the directory already exists.

Example:

```python
from pathlib import Path

folder = Path("project/data/raw")
folder.mkdir(parents=True, exist_ok=True)
```

### 9.2 `Path.iterdir()`

Returns an iterator over the immediate contents of a directory.

```python
from pathlib import Path

for item in Path("project").iterdir():
    print(item)
```

It does not recursively visit nested directories.

### 9.3 `Path.glob(pattern)`

Finds paths matching a pattern within a directory.

```python
from pathlib import Path

for file_path in Path("data").glob("*.csv"):
    print(file_path)
```

Common patterns:
- `*.csv` — names ending in `.csv` in the selected directory.
- `report_*.txt` — text files whose names begin with `report_`.
- `data_??.csv` — `?` matches one character.

### 9.4 `Path.rglob(pattern)`

Searches recursively through subdirectories.

```python
from pathlib import Path

for file_path in Path("project").rglob("*.csv"):
    print(file_path)
```

Use `glob()` for one directory level and `rglob()` for recursive searching.

## 10. Reading and writing text with `pathlib`

### 10.1 `Path.read_text()`

Reads an entire text file and returns a string.

```python
from pathlib import Path

content = Path("notes.txt").read_text(encoding="utf-8")
print(content)
```

### 10.2 `Path.write_text()`

Writes a string to a file and returns the number of characters written.

```python
from pathlib import Path

characters_written = Path("notes.txt").write_text(
    "Learning Python file operations.",
    encoding="utf-8"
)

print(characters_written)
```

If the file already exists, `write_text()` replaces its contents.

### 10.3 `Path.read_bytes()` and `Path.write_bytes()`

These methods read and write binary data.

```python
from pathlib import Path

file_path = Path("sample.bin")

file_path.write_bytes(b"\x41\x42\x43")
data = file_path.read_bytes()

print(data)
```

- `read_bytes()` returns `bytes`.
- `write_bytes(data)` returns the number of bytes written.

For large files, avoid loading all content into memory. Use file objects and process data in chunks.

## 11. Renaming and deleting with `pathlib`

### 11.1 `Path.rename(target)`

Renames or moves a path.

```python
from pathlib import Path

Path("old_report.txt").rename("new_report.txt")
```

Returns the target path. It may raise errors if the source does not exist or the operation is not permitted.

### 11.2 `Path.replace(target)`

Renames a path while replacing an existing destination when the operating system permits it.

```python
from pathlib import Path

Path("temporary.txt").replace("final.txt")
```

Use this when replacement is intentional.

### 11.3 `Path.unlink(missing_ok=False)`

Removes a file or symbolic link.

```python
from pathlib import Path

Path("old_report.txt").unlink()
```

If the path is missing, the default behavior is to raise `FileNotFoundError`. With `missing_ok=True`, a missing path is ignored.

```python
Path("old_report.txt").unlink(missing_ok=True)
```

It does not remove directories.

### 11.4 `Path.rmdir()`

Removes an empty directory.

```python
from pathlib import Path

Path("empty_folder").rmdir()
```

It raises an error if the directory is not empty.

## 12. File metadata with `pathlib`

### 12.1 `Path.stat()`

Returns filesystem metadata.

```python
from pathlib import Path

information = Path("students.csv").stat()

print("Size:", information.st_size)
print("Modified:", information.st_mtime)
print("Change/creation time field:", information.st_ctime)
```

Important attributes:
- `st_size`: size in bytes.
- `st_mtime`: last modification time as a timestamp.
- `st_ctime`: platform-dependent; on Windows it commonly represents creation time, while on Unix-like systems it represents metadata-change time.
- `st_atime`: last access time.

Convert a timestamp:

```python
from pathlib import Path
from datetime import datetime

timestamp = Path("students.csv").stat().st_mtime
print(datetime.fromtimestamp(timestamp))
```

### 12.2 `Path.is_relative_to()`

Checks whether a path is relative to another path.

```python
from pathlib import Path

path = Path("/project/data/students.csv")
base = Path("/project")

print(path.is_relative_to(base))
```

This is available in modern Python versions. It checks the path relationship; it does not by itself resolve every security concern involving symbolic links or untrusted paths.

## 13. The `shutil` module

The `shutil` module provides higher-level file and directory operations.

```python
import shutil
```

It is commonly used for copying files, copying directory trees, moving files and folders, removing directory trees, creating/extracting archives, and inspecting disk usage.

## 14. Copying files with `shutil`

### 14.1 `shutil.copyfile(src, dst)`

Copies the contents of one file to another.

```python
import shutil

shutil.copyfile("source.txt", "destination.txt")
```

It copies file contents, not the source file's metadata. The destination must be a file path, not an existing directory. Returns the destination path.

### 14.2 `shutil.copy(src, dst)`

Copies a file's contents and permission mode.

```python
import shutil

shutil.copy("source.txt", "backup/source.txt")
```

If `dst` is a directory, the source file is copied into that directory using its original name. Returns the destination path.

### 14.3 `shutil.copy2(src, dst)`

Copies a file and attempts to preserve additional metadata, such as modification times.

```python
import shutil

shutil.copy2("source.txt", "backup/source.txt")
```

It preserves more metadata than `copy()`, but not necessarily every filesystem attribute.

### 14.4 Comparison

| Function | Copies contents | Copies permission mode | Attempts to preserve more metadata |
|---|---:|---:|---:|
| `copyfile()` | Yes | No | No |
| `copy()` | Yes | Yes | No |
| `copy2()` | Yes | Yes | Yes |

Choose the simplest function that meets the requirement.

## 15. Copying directories with `shutil.copytree()`

### Syntax

```python
shutil.copytree(
    src,
    dst,
    symlinks=False,
    ignore=None,
    copy_function=shutil.copy2,
    ignore_dangling_symlinks=False,
    dirs_exist_ok=False
)
```

Copies a directory tree recursively.

```python
import shutil

shutil.copytree("project", "project_backup")
```

The destination normally must not already exist.

To allow an existing destination directory:

```python
shutil.copytree(
    "project",
    "project_backup",
    dirs_exist_ok=True
)
```

Important parameters:
- `src`: source directory.
- `dst`: destination directory.
- `symlinks`: controls whether symbolic links are copied as links rather than followed.
- `ignore`: optional function that selects names to ignore.
- `copy_function`: function used to copy individual files.
- `dirs_exist_ok`: allows an existing destination directory.

Ignore cache folders:

```python
import shutil

def ignore_cache(directory, names):
    return {"__pycache__"} if "__pycache__" in names else set()

shutil.copytree(
    "project",
    "project_backup",
    ignore=ignore_cache,
    dirs_exist_ok=True
)
```

The ignore function receives the current directory and its entry names, and returns the names to ignore.

## 16. Moving files and directories with `shutil.move()`

### Syntax

```python
shutil.move(src, dst, copy_function=shutil.copy2)
```

Example:

```python
import shutil

shutil.move("report.txt", "archive/report.txt")
```

If the destination is a directory, the source is moved inside it. If the move cannot be performed as a direct rename, the function may copy and then remove the source.

It returns the destination path.

## 17. Deleting directory trees with `shutil.rmtree()`

Removes a directory and all its contents recursively.

```python
import shutil

shutil.rmtree("old_project")
```

**Important:** This is destructive. It can permanently remove many files and subdirectories. Confirm the target carefully before running it, and never use it on a path built from unvalidated user input.

A basic guard for a known temporary folder:

```python
from pathlib import Path
import shutil

temporary_folder = Path("temporary_output")

if temporary_folder.is_dir() and temporary_folder.name == "temporary_output":
    shutil.rmtree(temporary_folder)
```

The name check is only a basic guard, not a complete security boundary. Applications handling untrusted paths need stronger validation and controlled directory ownership.

`shutil.rmtree()` supports parameters such as `ignore_errors` and error callbacks; newer Python versions also provide `onexc`. Prefer handling errors explicitly rather than silently ignoring them.

## 18. Disk usage with `shutil.disk_usage()`

Returns disk usage information for a path.

```python
import shutil

usage = shutil.disk_usage(".")

print("Total:", usage.total)
print("Used:", usage.used)
print("Free:", usage.free)
```

The result is a named tuple with byte counts.

Convert bytes to megabytes:

```python
free_mb = usage.free / (1024 * 1024)
print(f"Free space: {free_mb:.2f} MB")
```

## 19. Creating and extracting archives

### 19.1 `shutil.make_archive()`

Creates an archive from a directory tree.

```python
import shutil

archive_path = shutil.make_archive(
    "project_backup",
    "zip",
    root_dir=".",
    base_dir="project"
)

print(archive_path)
```

Arguments:
- `base_name`: output archive name without the format extension.
- `format`: format such as `"zip"`, `"tar"`, `"gztar"`, or `"bztar"`.
- `root_dir`: directory used as the archive root.
- `base_dir`: directory inside `root_dir` to archive.

Returns the resulting archive path.

### 19.2 `shutil.unpack_archive()`

Extracts an archive.

```python
import shutil

shutil.unpack_archive(
    "project_backup.zip",
    "extracted_project"
)
```

The destination directory is created if necessary. Extract only trusted archives or validate their contents and destination carefully. Archive extraction can create many files, and applications must protect against unsafe archive paths.

## 20. Choosing between `os`, `pathlib`, and `shutil`

| Task | Suitable tool |
|---|---|
| Get current working directory | `os.getcwd()` or `Path.cwd()` |
| Build a path | `os.path.join()` or `Path / component` |
| Check file/directory | `os.path.isfile()` / `isdir()` or `Path.is_file()` / `is_dir()` |
| List directory entries | `os.listdir()` or `Path.iterdir()` |
| Find matching files | `Path.glob()` / `Path.rglob()` |
| Create directories | `os.makedirs()` or `Path.mkdir()` |
| Read/write small text files | `Path.read_text()` / `Path.write_text()` |
| Rename a path | `os.rename()` or `Path.rename()` |
| Copy a file | `shutil.copy()` / `copy2()` |
| Copy a directory tree | `shutil.copytree()` |
| Move files or folders | `shutil.move()` |
| Delete a directory tree | `shutil.rmtree()` |
| Create an archive | `shutil.make_archive()` |
| Extract an archive | `shutil.unpack_archive()` |

A practical approach:
- Use `Path` to construct and inspect paths.
- Use `Path` methods for straightforward file and directory operations.
- Use `shutil` for copying, moving, recursive deletion, and archives.
- Use `os` for environment variables, working-directory changes, directory walking, and OS-specific functions.

## 21. Common filesystem exceptions

| Exception | Typical cause |
|---|---|
| `FileNotFoundError` | Requested file or directory does not exist |
| `FileExistsError` | A path already exists where a new one was expected |
| `PermissionError` | Process lacks required permissions |
| `NotADirectoryError` | A path component expected to be a directory is not one |
| `IsADirectoryError` | A file operation was attempted on a directory |
| `OSError` | General operating-system or filesystem failure |
| `shutil.Error` | A high-level copy operation encountered one or more errors |

Example:

```python
from pathlib import Path

path = Path("reports")

try:
    path.mkdir()
except FileExistsError:
    print("The directory already exists.")
except PermissionError:
    print("Permission denied.")
except OSError as error:
    print("Filesystem error:", error)
```

Catch specific expected exceptions first. A broad `OSError` handler can be useful at the boundary of a filesystem operation, but it should not hide failures that the program needs to report or recover from.

## 22. Practical program: File and folder inventory

**Task:** Create a program that lists all files and directories inside a selected folder.

Suggested steps:
1. Ask for a directory path.
2. Convert it to a `Path` object.
3. Check that it exists and is a directory.
4. Iterate over its immediate contents with `iterdir()`.
5. Display each entry's name and whether it is a file or directory.
6. Optionally display file size in bytes.

Extension: use `rglob("*")` to include nested entries.

## 23. Practical program: Organize files by extension

**Task:** Organize files in a folder into subfolders such as `Images`, `Documents`, `Spreadsheets`, and `Others`.

Suggested steps:
1. Define the source directory using `Path`.
2. Iterate through its files.
3. Read each file's suffix and normalize it with `.lower()`.
4. Map extensions to categories.
5. Create category folders with `mkdir(parents=True, exist_ok=True)`.
6. Move files using `shutil.move()` or `Path.rename()` when appropriate.
7. Avoid moving a folder into itself or repeatedly processing destination folders.

Example category mapping:

```python
categories = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".docx": "Documents",
    ".csv": "Spreadsheets",
    ".xlsx": "Spreadsheets"
}
```

Plan how to handle duplicate filenames before moving files. Do not overwrite existing files unintentionally.

## 24. Practical program: Create a project backup

**Task:** Copy a project directory into a backup directory.

Suggested steps:
1. Accept or define the project path.
2. Confirm the source exists and is a directory.
3. Choose a backup destination.
4. Use `shutil.copytree()`.
5. Decide whether an existing backup destination should cause an error or be updated.
6. Report success or a specific error.

Extension: create a ZIP archive with `shutil.make_archive()`.

## 25. Practical program: Find large files

**Task:** Search a directory tree and display files larger than a chosen size.

Suggested steps:
1. Use `Path.rglob("*")`.
2. Keep entries for which `is_file()` is true.
3. Read each file's size using `stat().st_size`.
4. Compare the size against a threshold.
5. Display the path and size in KB or MB.
6. Handle files that become unavailable during scanning.

This is useful for basic storage inspection and cleanup reports.

## 26. Practical application: Automated File Organizer

Build a command-line utility that organizes files in a chosen directory.

Suggested features:
- Display the current working directory.
- Accept a target folder path.
- Check whether the target exists.
- List files and folders.
- Categorize files by extension.
- Create category folders automatically.
- Move files into their categories.
- Show a summary of moved files.
- Offer a backup option before moving.
- Handle permission errors and duplicate filenames.

Suggested functions:

```python
def get_target_directory():
    pass

def scan_files(folder):
    pass

def get_category(file_path):
    pass

def create_category_folders(folder):
    pass

def organize_files(folder):
    pass

def create_backup(folder):
    pass

def main():
    pass
```

Keep scanning, categorization, backup, and move operations separate. Test the program on a temporary folder containing sample files before using it on important data.

## 27. Common mistakes and best practices

### Path mistakes

1. **Hard-coding separators.** Use `Path` or `os.path.join()` instead of manually joining path strings.
2. **Assuming the script directory is the working directory.** Check `Path.cwd()` or construct paths relative to a known project location.
3. **Confusing a file with a directory.** Use `is_file()` and `is_dir()`.
4. **Assuming a path exists because it was constructed.** Constructing a `Path` object does not create the filesystem entry.
5. **Using `mkdir()` for nested missing parents.** Use `parents=True` when parent directories may not exist.

### File-operation mistakes

1. **Using `os.rmdir()` on a non-empty directory.** It only removes empty directories.
2. **Using `os.remove()` to remove a directory.** Use `rmdir()` for an empty directory or `shutil.rmtree()` when recursive deletion is deliberately required.
3. **Confusing `copyfile()`, `copy()`, and `copy2()`.** Choose based on whether metadata should be preserved.
4. **Assuming `copytree()` merges into an existing destination by default.** Use `dirs_exist_ok=True` only when that behavior is intended.
5. **Deleting recursively without checking the target.** Verify the exact path before calling `rmtree()`.
6. **Ignoring duplicate names during file organization.** Define a collision policy before moving files.

### General best practices

- Prefer `pathlib` for readable, cross-platform path handling.
- Use `shutil` for high-level copying, moving, and archive operations.
- Use `with` when opening file objects.
- Handle expected filesystem exceptions.
- Avoid changing the process working directory unnecessarily.
- Do not assume filesystem operations always succeed.
- Test destructive operations on sample folders first.
- Do not follow or process symbolic links blindly.
- Avoid exposing environment variables that may contain secrets.
- Validate user-supplied paths, especially before deletion or archive extraction.

## 28. Function and method reference

### `os` and `os.path`

| Function | Main purpose | Return value |
|---|---|---|
| `os.getcwd()` | Get current working directory | Path string |
| `os.chdir(path)` | Change working directory | `None` |
| `os.listdir(path=".")` | List directory entry names | List of strings |
| `os.mkdir(path)` | Create one directory | `None` |
| `os.makedirs(name, exist_ok=False)` | Create directory tree | `None` |
| `os.rmdir(path)` | Remove empty directory | `None` |
| `os.remove(path)` | Remove file | `None` |
| `os.rename(src, dst)` | Rename/move path | `None` |
| `os.replace(src, dst)` | Replace destination with source path | `None` |
| `os.walk(top, ...)` | Traverse directory tree | Iterator of tuples |
| `os.getenv(key, default=None)` | Read environment variable | String or default |
| `os.path.join(*paths)` | Join path components | Path string |
| `os.path.exists(path)` | Check existence | Boolean |
| `os.path.isfile(path)` | Check regular file | Boolean |
| `os.path.isdir(path)` | Check directory | Boolean |
| `os.path.basename(path)` | Get final component | String |
| `os.path.dirname(path)` | Get directory portion | String |
| `os.path.splitext(path)` | Split final extension | Tuple of strings |
| `os.path.abspath(path)` | Make absolute path representation | Path string |
| `os.path.getsize(path)` | Get size in bytes | Integer |
| `os.path.getmtime(path)` | Get modification timestamp | Float |

### `pathlib.Path`

| Property / method | Main purpose | Return value |
|---|---|---|
| `Path.cwd()` | Current working directory | `Path` |
| `Path.home()` | User home directory | `Path` |
| `Path.exists()` | Check existence | Boolean |
| `Path.is_file()` | Check regular file | Boolean |
| `Path.is_dir()` | Check directory | Boolean |
| `Path.iterdir()` | Iterate immediate entries | Iterator of `Path` |
| `Path.glob(pattern)` | Match entries in one directory level | Iterator of `Path` |
| `Path.rglob(pattern)` | Match recursively | Iterator of `Path` |
| `Path.mkdir(parents=False, exist_ok=False)` | Create directory | `None` |
| `Path.read_text(encoding=...)` | Read text | String |
| `Path.write_text(data, encoding=...)` | Write text | Number of characters written |
| `Path.read_bytes()` | Read binary data | `bytes` |
| `Path.write_bytes(data)` | Write binary data | Number of bytes written |
| `Path.rename(target)` | Rename/move path | Target `Path` |
| `Path.replace(target)` | Replace destination path | Target `Path` |
| `Path.unlink(missing_ok=False)` | Remove file or link | `None` |
| `Path.rmdir()` | Remove empty directory | `None` |
| `Path.stat()` | Get filesystem metadata | `os.stat_result` |
| `Path.resolve()` | Resolve path to absolute form | `Path` |

### `shutil`

| Function | Main purpose | Return value |
|---|---|---|
| `shutil.copyfile(src, dst)` | Copy file contents | Destination path |
| `shutil.copy(src, dst)` | Copy file and permission mode | Destination path |
| `shutil.copy2(src, dst)` | Copy file and attempt to preserve metadata | Destination path |
| `shutil.copytree(src, dst, ...)` | Copy directory tree | Destination path |
| `shutil.move(src, dst)` | Move file or directory | Destination path |
| `shutil.rmtree(path)` | Remove directory tree | `None` |
| `shutil.disk_usage(path)` | Get total, used, and free disk space | Named tuple |
| `shutil.make_archive(...)` | Create archive | Archive path |
| `shutil.unpack_archive(...)` | Extract archive | `None` |

## 29. Independent practice questions

Create your solutions in `practice.py`. Use a temporary practice directory so experiments do not affect important files.

### A. `os` basics

1. Print the current working directory using `os.getcwd()`.
2. List all entries in the current directory using `os.listdir()`.
3. Print the entries in sorted order.
4. Create a directory named `practice_folder`.
5. Create a nested directory structure using `os.makedirs()`.
6. Check whether a given path exists.
7. Check whether a path is a file or directory.
8. Rename a text file using `os.rename()`.
9. Remove an empty directory.
10. Display the absolute path of a relative path.
11. Extract the filename and directory portion using `basename()` and `dirname()`.
12. Separate a filename from its extension using `splitext()`.
13. Display the size of a file in bytes.
14. Display the last modification time of a file.
15. Walk through a directory tree and print all file paths.

### B. `pathlib` basics

16. Create a `Path` object for a project directory.
17. Construct a nested file path using the `/` operator.
18. Print the current directory and home directory.
19. Display the name, stem, suffix, and parent of a path.
20. Create nested directories with `mkdir(parents=True, exist_ok=True)`.
21. List the immediate contents of a directory with `iterdir()`.
22. Find all `.txt` files using `glob()`.
23. Find all `.csv` files recursively using `rglob()`.
24. Read a text file using `read_text()`.
25. Write text to a file using `write_text()`.
26. Copy the bytes of one small binary file to another using `read_bytes()` and `write_bytes()`.
27. Rename a file using `Path.rename()`.
28. Remove a file using `unlink()`.
29. Display a file's size and modification time using `stat()`.
30. Check whether one path is relative to another using `is_relative_to()`.

### C. `shutil` operations

31. Copy a file using `shutil.copyfile()`.
32. Copy a file using `shutil.copy()` and compare its metadata with the source.
33. Copy a file using `shutil.copy2()`.
34. Copy an entire directory tree.
35. Copy a directory tree while ignoring `__pycache__`.
36. Move a file into an archive folder.
37. Move a directory to another location.
38. Delete a temporary directory tree after verifying its path.
39. Display total, used, and free disk space.
40. Create a ZIP archive of a practice folder.
41. Extract the ZIP archive into a new directory.

### D. Integrated tasks

42. Create a program that lists files grouped by extension.
43. Find all files larger than a user-specified size.
44. Organize files into folders according to their extensions.
45. Create a backup copy of a selected folder.
46. Generate a text report containing all file paths and sizes in a directory tree.
47. Find the five largest files in a directory tree.
48. Read a directory path from an environment variable, with a default fallback.
49. Build a command-line utility that creates a project directory structure.
50. Build an automated file organizer with a backup option and duplicate-name handling.

## 30. Interview and revision questions

1. What is the purpose of the `os` module?
2. What is the difference between an absolute path and a relative path?
3. What is the current working directory?
4. Is the current working directory always the directory containing the Python script?
5. What is the difference between `os.getcwd()` and `os.chdir()`?
6. What does `os.listdir()` return?
7. What is the difference between `os.mkdir()` and `os.makedirs()`?
8. What is the difference between `os.remove()` and `os.rmdir()`?
9. What is the difference between `os.rename()` and `os.replace()`?
10. What information does `os.walk()` yield?
11. What is the purpose of `os.path.join()`?
12. What is the difference between `os.path.basename()` and `os.path.dirname()`?
13. What does `os.path.splitext()` return?
14. What is the difference between `os.path.exists()`, `isfile()`, and `isdir()`?
15. What is an environment variable?
16. What is the difference between `os.getenv()` and accessing `os.environ` with square brackets?
17. What is `pathlib`?
18. What is the advantage of using `Path` objects instead of manually concatenating path strings?
19. What does the `/` operator do with `Path` objects?
20. What is the difference between `Path.glob()` and `Path.rglob()`?
21. What is the difference between `Path.iterdir()` and `Path.rglob()`?
22. What is the difference between `Path.name`, `stem`, and `suffix`?
23. What does `Path.resolve()` do?
24. What is the difference between `Path.unlink()` and `Path.rmdir()`?
25. What is the purpose of `Path.mkdir(parents=True, exist_ok=True)`?
26. What is the purpose of the `shutil` module?
27. What is the difference between `shutil.copyfile()`, `copy()`, and `copy2()`?
28. What does `shutil.copytree()` do?
29. What is the purpose of `dirs_exist_ok` in `copytree()`?
30. What is the difference between copying and moving a file?
31. What does `shutil.move()` return?
32. Why should `shutil.rmtree()` be used carefully?
33. What information does `shutil.disk_usage()` return?
34. How can Python create a ZIP archive?
35. How can Python extract an archive?
36. When would you choose `os` over `pathlib`?
37. When would you choose `shutil`?
38. Why is hard-coding path separators discouraged?
39. What filesystem exceptions should a program be prepared to handle?
40. What precautions should be taken before moving or deleting user files?

## 31. Quick summary

- `os` provides operating-system and environment interaction.
- `os.path` provides platform-aware path-string utilities.
- `pathlib.Path` provides readable, object-oriented path handling.
- `Path` objects can be joined with the `/` operator.
- `glob()` searches one directory level; `rglob()` searches recursively.
- `Path.read_text()` and `write_text()` simplify basic text-file operations.
- `shutil` provides higher-level copy, move, directory-tree, and archive operations.
- `copyfile()`, `copy()`, and `copy2()` differ in metadata preservation.
- `rmtree()` is destructive and must be used only after careful path validation.
- Handle filesystem exceptions and do not assume every operation succeeds.
- Prefer cross-platform path tools over hard-coded separators.
