r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I10: I10. sorted() and key functions

❓ Interview question: How do you sort data by a custom rule? Is Python's sort
stable?  ✅ Answer: Use sorted(iterable, key=function) to return a new sorted
list, or list.sort() to sort in place (it returns None). The key function says
what to compare. Python's sort is stable, so items with equal keys keep their
original order. Use a tuple key for multi-level sorting.

Run:  python A5_I10_sorted_and_key_functions.py

Expected output:
    [('Bo', 25), ('Di', 25), ('Ana', 30), ('Cy', 30)]
    [('Ana', 30), ('Cy', 30), ('Bo', 25), ('Di', 25)]
    None [1, 2, 3]
"""

people = [("Ana", 30), ("Bo", 25), ("Cy", 30), ("Di", 25)]

print(sorted(people, key=lambda p: p[1]))               # ties keep original order
print(sorted(people, key=lambda p: (-p[1], p[0])))      # oldest first, then by name

numbers = [3, 1, 2]
result = numbers.sort()
print(result, numbers)                                   # sort() returns None
