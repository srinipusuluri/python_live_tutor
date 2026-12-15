r"""Python Zero-to-Practice | 05 Data structures | Lesson 03: Set

A set is an unordered collection of unique values. Adding a duplicate does not
create another copy. Sets support union, intersection and difference
operations.

Run:  python 05_03_set.py

Expected output:
    ['blue', 'green', 'red']
    ['blue', 'green', 'red', 'yellow']
    {2, 3}
"""

colors = {"red", "blue", "red", "green"}  # Assign a value to colors
print(sorted(colors))  # Display this value in the output
colors.add("yellow")  # Call this method to perform the operation
print(sorted(colors))  # Display this value in the output
print({1, 2, 3} & {2, 3, 4})  # Display this value in the output
