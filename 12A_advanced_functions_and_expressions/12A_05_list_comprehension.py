r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 05: List Comprehension

A list comprehension builds a list in one readable line: [expression for item
in iterable if condition].

Run:  python 12A_05_list_comprehension.py

Expected output:
    [1, 4, 9, 16, 25, 36]
    [2, 4, 6]
    ['odd', 'even', 'odd', 'even']
    ['Ana', 'Bob', 'Cy']
"""

nums = [1, 2, 3, 4, 5, 6]
print([x * x for x in nums])                 # squares
print([x for x in nums if x % 2 == 0])       # only even numbers
print([("even" if x % 2 == 0 else "odd") for x in nums[:4]])

# Practical: clean up user input
raw = ["  Ana ", "BOB", " cy"]
print([name.strip().title() for name in raw])
