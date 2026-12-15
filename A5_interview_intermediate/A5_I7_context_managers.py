r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I7: I7. Context managers

❓ Interview question: What is a context manager and how does the with
statement work?  ✅ Answer: A context manager defines setup and cleanup code.
with calls __enter__ when the block starts and __exit__ when it ends, even if
an error occurs. If __exit__ returns True, the exception is suppressed. Common
uses are files, locks and database connections.

Run:  python A5_I7_context_managers.py

Expected output:
    open
    working
    close, error: ValueError
    program continues
"""

class Managed:
    def __enter__(self):
        print("open")
        return self
    def __exit__(self, exc_type, exc, traceback):
        print("close, error:", exc_type.__name__ if exc_type else None)
        return True               # True = swallow the exception

with Managed():
    print("working")
    raise ValueError("boom")

print("program continues")
