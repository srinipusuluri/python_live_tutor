r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 08: Generator Expressions

A generator expression looks like a list comprehension with parentheses. It
produces values one at a time instead of storing them all in memory.

Run:  python 12A_08_generator_expressions.py

Expected output:
    generator
    1 4
    333332833333500000
    True
"""

squares = (x * x for x in range(1, 6))
print(type(squares).__name__)
print(next(squares), next(squares))   # values are produced on demand

# Practical: add a million squares without creating a million-item list
total = sum(x * x for x in range(1_000_000))
print(total)

print(any(n > 990_000 for n in range(1_000_000)))  # stops as soon as it finds one
