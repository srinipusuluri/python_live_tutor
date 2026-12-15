r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I6: I6. *args and **kwargs

❓ Interview question: What are *args and **kwargs?  ✅ Answer: *args collects
extra positional arguments into a tuple and **kwargs collects extra keyword
arguments into a dictionary. They let a function accept a flexible number of
arguments and forward them to another function. At a call site, * and **
unpack a list or dict into arguments.

Run:  python A5_I6_args_and_kwargs.py

Expected output:
    calling area with args=(3,) kwargs={'height': 4}
    12
    10
    12
"""

def log_call(func, *args, **kwargs):
    print(f"calling {func.__name__} with args={args} kwargs={kwargs}")
    return func(*args, **kwargs)

def area(width, height=1):
    return width * height

print(log_call(area, 3, height=4))

values = [5, 2]
print(area(*values))                 # unpack a list into arguments
print(area(**{"width": 6, "height": 2}))
