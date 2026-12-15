r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 02: Generators

A function that uses yield becomes a generator. It pauses at each yield and
continues from there on the next request, so it can produce huge or endless
sequences with little memory.

Run:  python 12C_02_generators.py

Expected output:
    [5, 4, 3, 2, 1]
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    [[1, 2], [3, 4], [5]]
"""

def countdown(n):
    while n > 0:
        yield n
        n -= 1

print(list(countdown(5)))

def fibonacci():                 # endless sequence
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

from itertools import islice
print(list(islice(fibonacci(), 10)))     # take only the first 10

def read_in_batches(items, size):        # practical: batch processing
    for i in range(0, len(items), size):
        yield items[i:i + size]

print(list(read_in_batches([1, 2, 3, 4, 5], 2)))
