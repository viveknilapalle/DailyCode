# Day 17 — File Handling

## 1. Introduction

Variables hold data while a program is running. Files allow programs to store information persistently so it remains available after the program exits.

File handling is useful for saving notes, reports, logs, settings, user information, and data produced by applications.

This lesson covers:
- File paths and the `open()` function.
- Reading, writing, and appending.
- File modes and file methods.
- The `with` statement.
- File pointers with `seek()` and `tell()`.
- Text files, binary files, and encoding.
- File-related exceptions.
- A practical notes manager.

---

## 2. Files and File Paths

A file is a named collection of data stored on a storage device.

Examples:
- `notes.txt` — plain text.
- `report.csv` — tabular data.
- `settings.json` — structured data.
- `photo.jpg` — image.
- `document.pdf` — document.

### 2.1 Relative and absolute paths

A **relative path** is interpreted from the process's current working directory:

```python
open("notes.txt", "r")
```

An **absolute path** identifies the full location:

```python
open(r"D:\PythonProjects\notes.txt", "r")
```

On Windows, a raw string (`r"..."`) avoids many backslash escape issues. Forward slashes also work in many Windows paths.

### 2.2 Current working directory

A relative path is based on the current working directory, which is not necessarily the directory containing the Python file.

```python
import os
print(os.getcwd())
```

Or:

```python
from pathlib import Path
print(Path.cwd())
```

---

## 3. Opening a File with `open()`

Python's built-in `open()` function opens a file and returns a file object.

### 3.1 Syntax

```python
file_object = open(file, mode="r", encoding=None)
```

Common parameters:

| Parameter | Meaning |
|---|---|
| `file` | File path |
| `mode` | Operation mode |
| `encoding` | Text encoding |
| `errors` | How encoding/decoding errors are handled |
| `newline` | Newline handling in text mode |
| `buffering` | Buffering behavior |

Example:

```python
file = open("notes.txt", "r", encoding="utf-8")
print(type(file))
file.close()
```

`open()` returns a file object that provides methods for reading, writing, seeking, and closing.

---

## 4. File Opening Modes

The mode determines what operations are allowed and what happens if the file already exists.

| Mode | Purpose | Existing file | Missing file |
|---|---|---|---|
| `"r"` | Read text | Opens | `FileNotFoundError` |
| `"w"` | Write text | Truncates contents | Creates |
| `"a"` | Append text | Writes at end | Creates |
| `"x"` | Exclusive creation | `FileExistsError` | Creates |
| `"rb"` | Read binary | Opens | `FileNotFoundError` |
| `"wb"` | Write binary | Truncates | Creates |
| `"ab"` | Append binary | Writes at end | Creates |

### 4.1 Read mode — `"r"`

```python
file = open("notes.txt", "r", encoding="utf-8")
```

The file must exist. It is not created automatically.

### 4.2 Write mode — `"w"`

```python
file = open("notes.txt", "w", encoding="utf-8")
```

Creates a missing file or removes the existing contents before writing. Be careful: this can overwrite important data.

### 4.3 Append mode — `"a"`

```python
file = open("notes.txt", "a", encoding="utf-8")
```

Preserves existing content and adds new writes at the end.

### 4.4 Exclusive creation — `"x"`

```python
file = open("new_file.txt", "x", encoding="utf-8")
```

Creates a new file, but raises `FileExistsError` if the path already exists.

### 4.5 Combined read/write modes

| Mode | Meaning |
|---|---|
| `"r+"` | Read and write; file must exist |
| `"w+"` | Read and write; truncates or creates |
| `"a+"` | Read and append; creates if missing |
| `"rb+"` | Read and write binary |
| `"wb+"` | Read and write binary; truncates or creates |
| `"ab+"` | Read and append binary |

In append modes, writes go to the end even if the current position is changed.

---

## 5. Writing to a Text File

### 5.1 `write()`

`write()` writes a string and returns the number of characters written.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    count = file.write("Learning Python file handling.")
    print(count)
```

### 5.2 Writing multiple lines

Use `\n` to separate lines:

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Day 17 - File Handling\n")
    file.write("Reading and writing files\n")
    file.write("Practising Python\n")
```

### 5.3 `writelines()`

`writelines()` writes an iterable of strings.

```python
lines = [
    "First line\n",
    "Second line\n",
    "Third line\n"
]

with open("notes.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
```

**Important:** `writelines()` does not automatically add newline characters. Include `\n` where required.

---

## 6. Reading from a Text File

### 6.1 `read()`

Reads and returns the remaining content as a string.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

You can specify a maximum number of characters:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read(10)
    print(content)
```

`read(size=-1)` reads up to `size` characters. The default `-1` reads to the end. At end-of-file, another read returns an empty string.

### 6.2 `readline()`

Reads one line from the current position:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    first_line = file.readline()
    second_line = file.readline()
    print(first_line, second_line)
```

An optional size limits the number of characters returned.

### 6.3 `readlines()`

Reads the remaining lines and returns a list of strings:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
```

A line may include its trailing newline character.

### 6.4 Reading methods compared

| Method | Return value | Behavior |
|---|---|---|
| `read()` | String | Reads remaining content |
| `read(size)` | String | Reads up to a character limit |
| `readline()` | String | Reads one line |
| `readlines()` | List of strings | Reads remaining lines into a list |

### 6.5 Iterating over a file

For large text files, line-by-line iteration is usually more memory-efficient than `readlines()`:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line, end="")
```

A file object is iterable and yields lines one at a time.

---

## 7. Appending to a File

Append mode preserves old content and adds new content at the end.

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("New content added.\n")
```

Example with multiple lines:

```python
new_lines = ["Day 18 - JSON and CSV\n", "Day 19 - pathlib\n"]

with open("notes.txt", "a", encoding="utf-8") as file:
    file.writelines(new_lines)
```

### `"w"` vs `"a"`

If the file contains:

```text
Python
Java
```

Using `"w"` and writing `"C++\n"` leaves:

```text
C++
```

Using `"a"` and writing `"C++\n"` leaves:

```text
Python
Java
C++
```

---

## 8. Closing a File

A file should be closed after use so the associated operating-system resource is released and buffered data can be flushed.

```python
file = open("notes.txt", "r", encoding="utf-8")
content = file.read()
file.close()
```

The `closed` attribute indicates whether a file object is closed:

```python
file = open("notes.txt", "r", encoding="utf-8")
print(file.closed)  # False
file.close()
print(file.closed)  # True
```

---

## 9. The `with` Statement

The `with` statement uses a context manager to manage a resource. For files, it automatically closes the file when the block exits, including when an exception occurs.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

Writing:

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello, Python!")
```

Appending:

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("\nAnother entry.")
```

Prefer `with open(...)` for ordinary file operations instead of manually calling `close()`.

---

## 10. File Pointers: `tell()` and `seek()`

A file object maintains a current stream position. Reads and writes generally use that position, subject to the mode.

### 10.1 `tell()`

Returns the current stream position:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.tell())
    file.read(5)
    print(file.tell())
```

In text mode, the returned value is an opaque position indicator. It is safest to use it to restore a position previously obtained from the same text stream, rather than assuming it is always a character count.

### 10.2 `seek()`

Changes the stream position.

```python
file.seek(offset, whence=0)
```

- `offset`: offset or position.
- `whence=0`: from the beginning.
- `whence=1`: from the current position.
- `whence=2`: from the end.

For text streams, the most portable uses are `seek(0)` and restoring a position previously returned by `tell()`.

Example:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read(5))
    file.seek(0)
    print(file.read())
```

Binary streams support byte-oriented seeking:

```python
with open("sample.bin", "rb") as file:
    file.seek(5)
    data = file.read(4)
    print(data)
```

---

## 11. Text Files and Binary Files

### 11.1 Text files

Text files represent characters using an encoding such as UTF-8. Examples include `.txt`, `.py`, `.csv`, `.json`, and `.html`.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(type(content))  # str
```

### 11.2 Binary files

Binary files are handled as bytes. Examples include images, audio, PDFs, ZIP archives, and executable files.

```python
with open("photo.jpg", "rb") as file:
    data = file.read()

print(type(data))  # bytes
```

### 11.3 Writing bytes

```python
data = bytes([65, 66, 67, 68])

with open("sample.bin", "wb") as file:
    file.write(data)
```

Reading:

```python
with open("sample.bin", "rb") as file:
    content = file.read()

print(content)  # b'ABCD'
```

### 11.4 Copying a binary file

For a small file:

```python
with open("source.jpg", "rb") as source:
    data = source.read()

with open("copy.jpg", "wb") as destination:
    destination.write(data)
```

For large files, copy in chunks to avoid loading the whole file into memory:

```python
with open("source.jpg", "rb") as source:
    with open("copy.jpg", "wb") as destination:
        while chunk := source.read(8192):
            destination.write(chunk)
```

The assignment expression `:=` requires Python 3.8 or later.

---

## 12. Character Encoding

Files store bytes. An encoding defines how bytes represent text characters.

### 12.1 UTF-8

UTF-8 is widely used and supports characters from many writing systems.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello, नमस्कार, Python!")
```

Read using the matching encoding:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read())
```

### 12.2 Encoding errors

If bytes cannot be decoded using the chosen encoding, Python may raise `UnicodeDecodeError`.

The `errors` parameter controls how encoding or decoding errors are handled.

| Value | Behavior |
|---|---|
| `"strict"` | Raise an exception; default |
| `"ignore"` | Skip problematic data |
| `"replace"` | Replace problematic data with a replacement character |

Example:

```python
with open(
    "notes.txt",
    "r",
    encoding="utf-8",
    errors="replace"
) as file:
    content = file.read()
```

Use `"ignore"` and `"replace"` carefully because they can hide data problems or lose information. Prefer identifying the correct encoding.

---

## 13. File-Related Exceptions

| Exception | Typical cause |
|---|---|
| `FileNotFoundError` | Requested file or directory is missing |
| `FileExistsError` | Exclusive creation target already exists |
| `PermissionError` | Operation is not permitted |
| `IsADirectoryError` | File operation was attempted on a directory |
| `UnicodeDecodeError` | Bytes cannot be decoded with the selected encoding |
| `OSError` | Broader operating-system-related failure |

### 13.1 Handle a missing file

```python
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        content = file.read()

except FileNotFoundError:
    print("File not found.")
```

### 13.2 Handle permission failure

```python
try:
    with open("protected.txt", "w", encoding="utf-8") as file:
        file.write("New content")

except PermissionError:
    print("You do not have permission to write to this file.")
```

Whether a permission error occurs depends on the operating system and file permissions.

### 13.3 Handle an existing file in `"x"` mode

```python
try:
    with open("report.txt", "x", encoding="utf-8") as file:
        file.write("New report")

except FileExistsError:
    print("The file already exists.")
```

### 13.4 Handle decoding errors

```python
try:
    with open("data.txt", "r", encoding="utf-8") as file:
        content = file.read()

except UnicodeDecodeError:
    print("The file could not be decoded as UTF-8.")
```

Catch specific exceptions when possible. Use broad `OSError` handling only when it makes sense for the application.

---

## 14. File Attributes and Methods

### 14.1 Attributes

| Attribute | Description |
|---|---|
| `file.name` | Name or path associated with the file object |
| `file.mode` | Mode used to open the file |
| `file.closed` | Whether the file is closed |

Example:

```python
file = open("notes.txt", "w", encoding="utf-8")

print(file.name)
print(file.mode)
print(file.closed)

file.close()
```

### 14.2 Methods reference

| Method | Purpose | Return value |
|---|---|---|
| `read(size=-1)` | Read remaining content or up to a size | `str` or `bytes` |
| `readline(size=-1)` | Read one line or up to a size | `str` or `bytes` |
| `readlines(hint=-1)` | Read remaining lines into a list | List |
| `write(data)` | Write text or bytes | Number written |
| `writelines(lines)` | Write an iterable of strings or bytes | `None` |
| `seek(offset, whence=0)` | Change stream position | New position |
| `tell()` | Get stream position | Position indicator |
| `flush()` | Flush buffered data | `None` |
| `close()` | Close the file | `None` |

Accepted data types depend on whether the file is opened in text or binary mode.

---

## 15. Practical Programs

### 15.1 Create and write a notes file

```python
notes = [
    "Python File Handling\n",
    "Reading files\n",
    "Writing files\n",
    "Appending files\n"
]

with open("python_notes.txt", "w", encoding="utf-8") as file:
    file.writelines(notes)

print("Notes saved successfully.")
```

### 15.2 Read and display a file

```python
try:
    with open("python_notes.txt", "r", encoding="utf-8") as file:
        content = file.read()

    print(content)

except FileNotFoundError:
    print("Notes file does not exist.")
```

### 15.3 Count lines, words, and characters

```python
with open("python_notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

line_count = len(content.splitlines())
word_count = len(content.split())
character_count = len(content)

print("Lines:", line_count)
print("Words:", word_count)
print("Characters:", character_count)
```

The character count includes spaces and newline characters present in the string.

### 15.4 Search for a word

```python
search_word = input("Enter a word to search: ").casefold()

with open("python_notes.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if search_word in line.casefold():
            print(f"Found on line {line_number}: {line.rstrip()}")
```

This is a case-insensitive substring search, not a whole-word-only search.

### 15.5 Append diary entries

```python
from datetime import date

entry = input("Write today's diary entry: ")

with open("diary.txt", "a", encoding="utf-8") as file:
    file.write(f"{date.today()}: {entry}\n")

print("Diary entry saved.")
```

### 15.6 Copy a text file

```python
with open("source.txt", "r", encoding="utf-8") as source:
    content = source.read()

with open("destination.txt", "w", encoding="utf-8") as destination:
    destination.write(content)
```

This reads the entire file into memory. For large files, process line by line or in chunks.

---

## 16. Practical Application — Simple Notes Manager

Build a command-line notes manager that stores notes in `notes.txt`.

### 16.1 Requirements

The application should support:
1. Adding a new note.
2. Displaying all saved notes.
3. Searching notes for a word or phrase.
4. Counting saved note lines.
5. Exiting the application.

### 16.2 Suggested function design

```python
def add_note():
    """Accept a note and append it to the notes file."""
    pass


def view_notes():
    """Read and display all saved notes."""
    pass


def search_notes():
    """Search saved notes for a phrase."""
    pass


def count_notes():
    """Display the number of saved note lines."""
    pass


def main():
    """Run the notes manager menu."""
    pass
```

### 16.3 Suggested flow

1. Display a menu.
2. Ask the user to choose an action.
3. For adding, accept text and append it to the file.
4. For viewing, read and display the file.
5. For searching, inspect each line and show matches.
6. For counting, calculate the number of saved lines.
7. Handle a file that does not exist yet.
8. Continue until the user chooses to exit.

### 16.4 Design considerations

- Use append mode so old notes are preserved.
- Use read mode for viewing and searching.
- Use UTF-8 encoding.
- Use `with` for every file operation.
- Handle `FileNotFoundError` where appropriate.
- Keep each menu operation in a separate function.
- Avoid loading a very large file entirely into memory when line-by-line processing is sufficient.

Example file contents:

```text
Revise Python functions.
Practise file handling.
Complete the calculator project.
Review exception handling.
```

---

## 17. Common Mistakes

### 17.1 Forgetting to close a file

Prefer a context manager:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

### 17.2 Using `"w"` instead of `"a"`

`"w"` truncates an existing file. Use `"a"` when previous content must be preserved.

### 17.3 Reading a file that does not exist

Read mode does not create a missing file. Handle `FileNotFoundError` or intentionally create the file first.

### 17.4 Expecting `writelines()` to add newlines

This does not insert separators:

```python
file.writelines(["Python", "Java", "C++"])
```

Include newline characters:

```python
file.writelines(["Python\n", "Java\n", "C++\n"])
```

### 17.5 Reading twice without seeking

After a read reaches the end, another `read()` normally returns an empty string. Use `seek(0)` to read again from the beginning.

### 17.6 Using text mode for binary data

Use `"rb"` or `"wb"` for images, PDFs, and other byte-oriented files.

### 17.7 Forgetting encoding

Specify `encoding="utf-8"` for predictable text handling unless another encoding is required.

### 17.8 Using an incorrect relative path

Relative paths are based on the current working directory. Inspect `Path.cwd()` when troubleshooting.

### 17.9 Loading huge files into memory

Use iteration or chunked reads instead of `read()` or `readlines()` for very large files.

---

## 18. Best Practices

1. Prefer `with open(...)` over manually opening and closing files.
2. Specify UTF-8 when working with text unless another encoding is required.
3. Choose modes carefully, especially `"w"` because it truncates.
4. Use append mode when old content must be preserved.
5. Use binary mode for images, PDFs, audio, and other byte-oriented files.
6. Handle expected file exceptions with specific exception types.
7. Use `pathlib` or carefully constructed paths instead of fragile working-directory assumptions.
8. Process large files incrementally.
9. Use clear file names and organize application data in suitable directories.
10. Avoid silently ignoring file errors.
11. Validate user-provided paths in applications that access files.
12. Be careful when overwriting or deleting important data.
13. Separate file operations from business logic where practical.
14. Test missing files, empty files, permission failures, and unusual text content.

---

## 19. Independent Practice Questions

Write your solutions in `practice.py`. Create additional sample files when needed. These are questions only; implement them independently.

### A. Opening and writing files

1. Create `sample.txt` and write a short message into it.
2. Write five lines of text into a file.
3. Create a file using exclusive creation mode and handle the case where it already exists.
4. Write a list of strings using `writelines()`.
5. Demonstrate why newline characters are needed with `writelines()`.
6. Overwrite an existing file and observe the result.
7. Append new content without removing old content.
8. Create a missing file using append mode.

### B. Reading files

9. Read and display the complete contents of a text file.
10. Read only the first ten characters.
11. Read the first line using `readline()`.
12. Read all lines using `readlines()` and display the list.
13. Read a file line by line using a loop.
14. Display each line with its line number.
15. Count the number of lines.
16. Count the total number of words.
17. Count the total number of characters.
18. Find the longest line in a text file.

### C. Appending, searching, and copying

19. Create a simple diary program that appends an entry.
20. Search for a given word in a text file.
21. Perform a case-insensitive search.
22. Display all line numbers where a phrase occurs.
23. Copy one text file into another.
24. Merge two text files into a third file.
25. Append the current date to each diary entry.
26. Remove blank lines while copying one text file into another.

### D. File modes and pointers

27. Demonstrate the difference between `"r"`, `"w"`, and `"a"`.
28. Use `"x"` mode and handle `FileExistsError`.
29. Open a file using `"r+"`, read content, and write new content.
30. Use `tell()` to inspect the stream position.
31. Use `seek(0)` to read a file again from the beginning.
32. Read a portion of a binary file using `seek()` and `read()`.
33. Display the `name`, `mode`, and `closed` attributes.
34. Demonstrate a second `read()` after the first read reaches end-of-file.

### E. Binary files and encoding

35. Create a binary file using `bytes`.
36. Read the binary file and display its contents.
37. Copy an image using binary mode.
38. Write and read text containing characters from multiple writing systems using UTF-8.
39. Demonstrate a decoding error using an intentionally incorrect encoding and a suitable sample file.
40. Compare `errors="replace"` with default strict decoding behavior.

### F. Exceptions and practical applications

41. Handle `FileNotFoundError` while reading a file.
42. Handle `PermissionError` where the operating system allows you to reproduce it.
43. Handle `FileExistsError` when creating a file with `"x"` mode.
44. Build a notes application that can add and view notes.
45. Extend the notes application with search functionality.
46. Store student names and marks in a text file.
47. Build a word-frequency counter that reads a text file.
48. Build a log writer that appends timestamped messages.
49. Merge multiple text files into one output file.
50. Build a file-based contact book that can add, display, and search contacts.

---

## 20. Interview and Revision Questions

1. What is file handling in Python?
2. Why are files useful compared with variables?
3. What is the purpose of `open()`?
4. What does `open()` return?
5. What is the default file-opening mode?
6. What is the difference between `"r"` and `"w"`?
7. What is the difference between `"w"` and `"a"`?
8. What does `"x"` mode do?
9. What is the difference between text and binary mode?
10. What is the purpose of `b` in a file mode?
11. What does `write()` return?
12. What is the difference between `write()` and `writelines()`?
13. Does `writelines()` add newline characters automatically?
14. What is the difference between `read()`, `readline()`, and `readlines()`?
15. What does `read(10)` do in text mode?
16. Why should files be closed?
17. What is the purpose of `with`?
18. Why is `with open()` generally preferred?
19. What is a file pointer?
20. What does `tell()` return?
21. What does `seek()` do?
22. What are the common `whence` values?
23. What is UTF-8?
24. Why should text-file encoding be specified?
25. What is the difference between `str` and `bytes`?
26. When should binary mode be used?
27. What causes `FileNotFoundError`?
28. What causes `PermissionError`?
29. What is `UnicodeDecodeError`?
30. How can you read a large file without loading it entirely into memory?
31. What is the difference between relative and absolute paths?
32. What is the current working directory?
33. Why might a relative path work in one execution environment but fail in another?
34. How does exception handling make file operations more reliable?
35. How would you design a notes manager using file handling?

---

## 21. Quick Summary

| Concept | Key point |
|---|---|
| `open()` | Opens a file and returns a file object |
| `"r"` | Read an existing file |
| `"w"` | Write; truncates an existing file or creates a new one |
| `"a"` | Append; preserves existing content |
| `"x"` | Create a new file and fail if it already exists |
| `"b"` | Binary mode |
| `read()` | Reads content and returns a string or bytes |
| `readline()` | Reads one line |
| `readlines()` | Reads remaining lines into a list |
| `write()` | Writes a string or bytes |
| `writelines()` | Writes an iterable without adding separators |
| `close()` | Closes the file object |
| `with` | Manages the file resource and closes it automatically |
| `tell()` | Returns the current stream position |
| `seek()` | Changes the stream position |
| UTF-8 | Common text encoding |
| `FileNotFoundError` | Requested file or directory is missing |
| `PermissionError` | Operation is not permitted |
| Binary mode | Reads or writes bytes rather than decoded text |

The central idea of Day 17 is to use files for persistent data storage. Choose the correct mode, use context managers to manage resources, specify text encoding, process large files efficiently, and handle expected file-related exceptions.
