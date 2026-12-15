r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 07: Unpacking

Unpacking assigns the items of a sequence to several names at once. A starred
name collects the leftovers, and ** merges dictionaries.

Run:  python 12C_07_unpacking.py

Expected output:
    1 [2, 3, 4]
    P ['Y', 'T', 'H', 'O'] N
    2 1
    {'theme': 'light', 'size': 16}
    Dallas 32.78 -96.8
"""

a, *b = [1, 2, 3, 4]
print(a, b)

first, *middle, last = "PYTHON"
print(first, middle, last)

x, y = 1, 2
x, y = y, x                  # swap without a temp variable
print(x, y)

defaults = {"theme": "light", "size": 12}
custom = {"size": 16}
print({**defaults, **custom})      # merge dicts; later wins

name, (lat, lon) = "Dallas", (32.78, -96.8)
print(name, lat, lon)
