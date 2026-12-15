r"""Python Zero-to-Practice | 03 Loops & control | Lesson 01: for loop

A for loop repeats a block for each item in a sequence, such as a list, string
or range. It is useful when you know what collection or sequence you want to
visit.

Run:  python 03_01_for_loop.py

Expected output:
    Fruit: apple
    Fruit: banana
    Fruit: mango
"""

for fruit in ["apple", "banana", "mango"]:  # Repeat this block for each item in the iterable
    print("Fruit:", fruit)  # Display this value in the output
