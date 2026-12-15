r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 09: Recursive Functions

A recursive function calls itself on a smaller problem. It needs a base case
that stops the recursion.

Run:  python 12A_09_recursive_functions.py

Expected output:
    120
    20
    [1, 2, 3, 4, 5]
"""

def factorial(n):
    if n <= 1:                 # base case
        return 1
    return n * factorial(n - 1)

print(factorial(5))

def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

print(sum_digits(2468))

def flatten(items):             # practical: flatten nested lists
    out = []
    for item in items:
        out.extend(flatten(item) if isinstance(item, list) else [item])
    return out

print(flatten([1, [2, [3, 4]], 5]))
