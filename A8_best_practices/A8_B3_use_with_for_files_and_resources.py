r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B3: B3. Use with for files and resources

✅ Best practice: open files, network connections and locks with a with
statement. The resource is closed automatically, even if an error happens in
the middle.  ❌ Avoid open() without close(). Forgotten files leak resources
and can lose unsaved data.

Run:  python A8_B3_use_with_for_files_and_resources.py

Expected output:
    read: first line
    read: second line
    File closed? True
    start cleanup
    working...
    end cleanup
"""

from contextlib import contextmanager

# 1. Files: closed automatically at the end of the block
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("first line\nsecond line\n")

with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print("read:", line.strip())
print("File closed?", file.closed)

# 2. Your own context manager
@contextmanager
def step(name):
    print("start", name)
    try:
        yield
    finally:                         # runs even if the block fails
        print("end", name)

with step("cleanup"):
    print("working...")
