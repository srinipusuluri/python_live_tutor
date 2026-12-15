r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I1: I1. List comprehension vs generator

❓ Interview question: What is the difference between a list comprehension and
a generator expression?  ✅ Answer: A list comprehension builds the whole list
in memory immediately. A generator expression is lazy: it produces one value
at a time and uses very little memory, but it can be consumed only once.

Run:  python A5_I1_list_comprehension_vs_generator.py

Expected output:
    True
    333328333350000
    0
"""

import sys

numbers = range(100_000)
as_list = [n * n for n in numbers]
as_gen = (n * n for n in numbers)

print(sys.getsizeof(as_list) > sys.getsizeof(as_gen))
print(sum(as_gen))
print(sum(as_gen))        # already used up -> 0
