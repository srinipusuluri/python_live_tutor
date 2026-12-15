r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 01: Decorators

A decorator wraps a function to add behavior without changing its code. The
@name syntax applies it when the function is defined.

Run:  python 12C_01_decorators.py

Expected output:
    Calling add(2, 3)
    Returned 5
    add
"""

from functools import wraps

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"Returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(2, 3)
print(add.__name__)    # still "add" thanks to wraps
