r"""Python Zero-to-Practice | 03 Loops & control | Lesson 02: while loop

A while loop repeats as long as its condition remains True. Update the state
inside the loop so that it eventually stops.

Run:  python 03_02_while_loop.py

Expected output:
    Count: 1
    Count: 2
    Count: 3
"""

count = 1  # Assign a value to count
while count <= 3:  # Repeat this block while the condition is true
    print("Count:", count)  # Display this value in the output
    count += 1  # Update the existing variable value
