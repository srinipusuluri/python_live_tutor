r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I4: I4. Iterable, iterator, generator

❓ Interview question: What is the difference between an iterable, an iterator
and a generator?  ✅ Answer: An iterable can produce an iterator (it has
__iter__), for example a list. An iterator remembers its position and returns
items with __next__ until StopIteration. A generator is a convenient way to
write an iterator using yield. Iterators and generators can be used only once.

Run:  python A5_I4_iterable_iterator_generator.py

Expected output:
    1 2
    True
    [1, 2]
    []
"""

numbers = [1, 2, 3]          # iterable
it = iter(numbers)           # iterator
print(next(it), next(it))

def two_values():
    yield 1
    yield 2

g = two_values()             # generator
print(iter(g) is g)          # a generator is its own iterator
print(list(g))
print(list(g))               # exhausted
