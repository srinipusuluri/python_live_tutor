r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B2: B2. List vs tuple

❓ Interview question: What is the difference between a list and a tuple?  ✅
Answer: A list is mutable (you can add, remove and change items); a tuple is
immutable. Because tuples are immutable and hashable (when their items are),
they can be dictionary keys or set members, and they are slightly lighter and
safer for fixed data.

Run:  python A4_B2_list_vs_tuple.py

Expected output:
    [3, 4, 5]
    Tuple error: 'tuple' object does not support item assignment
    Dallas
    List error: unhashable type: 'list'
"""

items = [3, 4]
items.append(5)
print(items)

point = (3, 4)
try:
    point[0] = 9
except TypeError as err:
    print("Tuple error:", err)

places = {(32.7, -96.8): "Dallas"}      # tuple as a dictionary key
print(places[(32.7, -96.8)])
try:
    {[1, 2]: "x"}                        # list cannot be a key
except TypeError as err:
    print("List error:", err)
