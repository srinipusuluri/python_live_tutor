r"""Python Zero-to-Practice | 12B Advanced strings & formatting | Lesson 01: F-Strings

f-strings place expressions inside {curly braces} in a string that starts with
f. You can also control formatting after a colon.

Run:  python 12B_01_f_strings.py

Expected output:
    Hello Maya
    Total: 58.50
    Population: 8,100,000
    left    |   right|
    name='Maya'
"""

name, price, qty = "Maya", 19.5, 3
print(f"Hello {name}")
print(f"Total: {price * qty:.2f}")        # expression + 2 decimals
print(f"Population: {8_100_000:,}")       # thousands separator
print(f"{'left':<8}|{'right':>8}|")        # alignment
print(f"{name=}")                         # debug form: shows name and value
