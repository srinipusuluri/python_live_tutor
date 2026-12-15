r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 09: Functional Programming

Functional style uses pure functions (same input gives the same output and no
side effects), immutable data and small composable pieces such as
functools.partial.

Run:  python 12E_09_functional_programming.py

Expected output:
    [11.0, 22.0] [10, 20]
    81
    HI
"""

from functools import partial

def add_tax_impure(prices):            # changes the caller's list
    for i in range(len(prices)):
        prices[i] = round(prices[i] * 1.1, 2)

def add_tax_pure(prices):              # returns a NEW list
    return [round(p * 1.1, 2) for p in prices]

original = [10, 20]
print(add_tax_pure(original), original)      # original untouched

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)           # pre-fill an argument
print(square(9))

def compose(f, g):
    return lambda x: f(g(x))

print(compose(str.upper, str.strip)("  hi "))
