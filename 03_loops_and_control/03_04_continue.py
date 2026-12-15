r"""Python Zero-to-Practice | 03 Loops & control | Lesson 04: continue

continue skips the remaining statements in the current iteration and moves to
the next iteration of the loop.

Run:  python 03_04_continue.py

Expected output:
    1
    2
    4
    5
"""

for number in range(1, 6):  # Repeat this block for each item in the iterable
    if number == 3:  # Check a condition; run the indented block when true
        continue  # Skip 3
    print(number)  # Display this value in the output
