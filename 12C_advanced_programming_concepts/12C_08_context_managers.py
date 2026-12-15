r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 08: Context Managers

A context manager sets something up and always cleans it up, even after an
error. The with statement uses it; open() is the best-known example.

Run:  python 12C_08_context_managers.py

Expected output:
    -> start write file
    <- end write file
    hello
"""

from contextlib import contextmanager
import os, tempfile

@contextmanager
def section(name):
    print(f"-> start {name}")
    try:
        yield
    finally:
        print(f"<- end {name}")      # always runs

path = os.path.join(tempfile.gettempdir(), "notes.txt")
with section("write file"):
    with open(path, "w") as f:        # file closes automatically
        f.write("hello\n")

with open(path) as f:
    print(f.read().strip())
