r"""Python Zero-to-Practice | 03 Loops & control | Lesson 06: range()

range() creates an iterable sequence of integers, commonly used with for.
range(stop), range(start, stop), and range(start, stop, step) control the
sequence. The stop value is excluded. In a for loop, range() sets how many
times the loop runs and which number it gets each time.

Run:  python 03_06_range.py

Expected output:
    [0, 1, 2, 3, 4]
    [2, 3, 4, 5]
    [10, 8, 6, 4, 2]
    0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 
    1 squared is 1
    2 squared is 4
    3 squared is 9
    4 squared is 16
    5 squared is 25
    0 3 6 9 12 
"""

print(list(range(5)))  # Display this value in the output
print(list(range(2, 6)))  # Display this value in the output
print(list(range(10, 0, -2)))  # Display this value in the output

# Using range() in a for loop
for i in range(15):  # i takes 0, 1, 2 ... 14 (15 is not included)
    print(i, end=" ")  # Stay on the same line
print()  # Move to a new line

for i in range(1, 6):  # Start at 1, stop before 6
    print(i, "squared is", i * i)

for i in range(0, 15, 3):  # Count in steps of 3
    print(i, end=" ")
print()
