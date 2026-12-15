r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B10: B10. try / except / else / finally

❓ Interview question: Explain try, except, else and finally.  ✅ Answer: try
holds the risky code. except handles a matching error. else runs only if no
exception occurred. finally always runs, whether or not an error happened,
which makes it right for cleanup.

Run:  python A4_B10_try_except_else_finally.py

Expected output:
    Success
    Done
    5.0
    Cannot divide by zero
    Done
    None
"""

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    else:
        print("Success")
        return result
    finally:
        print("Done")

print(divide(10, 2))
print(divide(1, 0))
