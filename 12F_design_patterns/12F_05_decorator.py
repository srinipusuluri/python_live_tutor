r"""Python Zero-to-Practice | 12F Design patterns | Lesson 05: Decorator

Decorator is a structural pattern that adds behavior to a function or object
without changing its code. Python has the @ syntax for it.

Run:  python 12F_05_decorator.py

Expected output:
    Calling add(2, 3)
    Returned 5
"""

from functools import wraps

def log_calls(func):                    # takes a function, returns a new one
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)  # run the original function
        print(f"Returned {result}")
        return result
    return wrapper

@log_calls                              # same as add = log_calls(add)
def add(a, b):
    return a + b

add(2, 3)
