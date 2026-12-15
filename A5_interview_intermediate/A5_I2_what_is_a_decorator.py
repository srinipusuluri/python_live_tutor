r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I2: I2. What is a decorator?

❓ Interview question: What is a decorator and why would you use one?  ✅
Answer: A decorator is a function that takes a function and returns a new
function that wraps it, adding behavior such as logging, timing, caching or
access checks without changing the original code. @name above a def is
shorthand for f = name(f). Use functools.wraps to keep the original name and
docstring.

Run:  python A5_I2_what_is_a_decorator.py

Expected output:
    2 greet
"""

from functools import wraps

def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

@count_calls
def greet(name):
    return f"Hi {name}"

greet("Ana")
greet("Bo")
print(greet.calls, greet.__name__)
