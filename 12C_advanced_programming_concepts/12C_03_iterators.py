r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 03: Iterators

An iterator is an object with __iter__ and __next__. iter() creates one from
any iterable and next() fetches the next value until StopIteration is raised.

Run:  python 12C_03_iterators.py

Expected output:
    a b c
    No more items
    [3, 2, 1]
"""

it = iter(["a", "b", "c"])
print(next(it), next(it), next(it))
try:
    next(it)
except StopIteration:
    print("No more items")

class Countdown:                      # custom iterator
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

print(list(Countdown(3)))
