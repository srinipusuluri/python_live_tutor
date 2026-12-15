r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 04: Reduce Function

functools.reduce combines all items of an iterable into one value by applying
a two-argument function again and again.

Run:  python 12A_04_reduce_function.py

Expected output:
    Sum: 15
    Product: 120
    Longest word: python
"""

from functools import reduce

nums = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, nums)
print("Sum:", total)

product = reduce(lambda a, b: a * b, nums)   # 5! = 120
print("Product:", product)

longest = reduce(lambda a, b: a if len(a) >= len(b) else b, ["py", "python", "code"])
print("Longest word:", longest)
