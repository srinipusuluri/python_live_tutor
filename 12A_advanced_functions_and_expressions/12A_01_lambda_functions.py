r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 01: Lambda Functions

A lambda is a small anonymous function written on one line: lambda arguments:
expression. It is handy for short throw-away logic such as a sort key.

Run:  python 12A_01_lambda_functions.py

Expected output:
    10
    ('bag', 30.0)
"""

double = lambda x: x * 2          # same as def double(x): return x * 2
print(double(5))

products = [("pen", 1.5), ("book", 12.0), ("bag", 30.0)]
# Practical use: tell sorted() how to compare items
by_price = sorted(products, key=lambda p: p[1], reverse=True)
print(by_price[0])
