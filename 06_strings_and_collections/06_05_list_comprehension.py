r"""Python Zero-to-Practice | 06 Strings & collections | Lesson 05: List comprehension

A list comprehension builds a new list from an iterable in a compact
expression. It can include a transformation and an optional condition.

Run:  python 06_05_list_comprehension.py

Expected output:
    [1, 4, 9, 16, 25]
    [2, 4]
"""

numbers = [1, 2, 3, 4, 5]  # Assign a value to numbers
squares = [n * n for n in numbers]  # Assign a value to squares
evens = [n for n in numbers if n % 2 == 0]  # Execute this statement as part of the example
print(squares)  # Display this value in the output
print(evens)  # Display this value in the output
