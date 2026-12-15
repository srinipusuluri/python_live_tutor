r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 02: Map Function

map(function, iterable) applies a function to every item and returns a lazy
iterator. Wrap it in list() to see the results.

Run:  python 12A_02_map_function.py

Expected output:
    [10.8, 21.6, 32.4]
    ['Ana', 'Bob']
"""

prices = [10, 20, 30]
with_tax = list(map(lambda p: round(p * 1.08, 2), prices))  # add 8% tax
print(with_tax)

names = ["ana", "bob"]
print(list(map(str.title, names)))  # use an existing function directly
