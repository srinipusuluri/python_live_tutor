r"""Python Zero-to-Practice | 12F Design patterns | Lesson 08: Strategy

Strategy is a behavioral pattern that lets you swap one algorithm for another
while the rest of the code stays the same.

Run:  python 12F_08_strategy.py

Expected output:
    regular 100
    student 80.0
    holiday 90
"""

def regular(price):                     # each strategy is one pricing rule
    return price

def student(price):
    return price * 0.8

def holiday(price):
    return price - 10

def checkout(price, strategy):          # works with any rule
    return strategy(price)

for rule in (regular, student, holiday):
    print(rule.__name__, checkout(100, rule))
