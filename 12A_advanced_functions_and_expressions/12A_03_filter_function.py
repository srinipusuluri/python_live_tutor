r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 03: Filter Function

filter(function, iterable) keeps only the items for which the function returns
True. The result is a lazy iterator.

Run:  python 12A_03_filter_function.py

Expected output:
    [82, 67, 91]
    ['Ana', 'Bob', 'Cy']
"""

scores = [45, 82, 67, 30, 91]
passed = list(filter(lambda s: s >= 50, scores))
print(passed)

raw = ["Ana", "", "Bob", None, "Cy"]
print(list(filter(None, raw)))  # drop empty / missing values
