r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B9: B9. What does range() return?

❓ Interview question: What does range() return, and does it create a list?  ✅
Answer: range() returns a lazy range object that produces numbers on demand,
so range(10**12) uses almost no memory. It supports len(), indexing, slicing
and membership tests. Convert it with list() when you need the numbers stored.

Run:  python A4_B9_what_does_range_return.py

Expected output:
    range(1, 10, 3) [1, 4, 7] 3
    range
    True
    3
    2
    1
"""

r = range(1, 10, 3)
print(r, list(r), len(r))
print(type(range(10**12)).__name__)       # huge, but no memory used
print(5 in range(0, 10, 5))
for i in range(3, 0, -1):                 # counting down
    print(i)
