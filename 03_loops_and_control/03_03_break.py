r"""Python Zero-to-Practice | 03 Loops & control | Lesson 03: break

break immediately exits the nearest enclosing loop. Use it when a stop
condition is reached before the loop naturally finishes.

Run:  python 03_03_break.py

Expected output:
    1
    2
    3
    Loop finished
"""

for number in range(1, 6):  # Repeat this block for each item in the iterable
    if number == 4:  # Check a condition; run the indented block when true
        break  # Stop when we reach 4
    print(number)  # Display this value in the output
print("Loop finished")  # Display this value in the output
