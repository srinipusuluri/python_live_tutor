r"""Python Zero-to-Practice | 08 Files & errors | Lesson 03: try / except

A try block contains code that might raise an exception. except handles a
matching exception so the program can respond instead of stopping
unexpectedly.

Run:  python 08_03_try_except.py

Expected output:
    Please provide a valid whole number.
"""

try:  # Start code that may raise an exception
    number = int("not-a-number")  # Assign a value to number
except ValueError:  # Handle the specified exception
    print("Please provide a valid whole number.")  # Display this value in the output
