r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 04: Closures

A closure is an inner function that remembers variables from the function that
created it, even after that outer function has finished.

Run:  python 12C_04_closures.py

Expected output:
    1 2 3
    1
    21
"""

def make_counter():
    count = 0
    def counter():
        nonlocal count          # modify the remembered variable
        count += 1
        return count
    return counter

c1, c2 = make_counter(), make_counter()
print(c1(), c1(), c1())     # c1 keeps its own state
print(c2())                 # c2 starts from scratch

def multiplier(factor):
    return lambda x: x * factor

triple = multiplier(3)
print(triple(7))
