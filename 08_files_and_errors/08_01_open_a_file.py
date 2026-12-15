r"""Python Zero-to-Practice | 08 Files & errors | Lesson 01: Open a file

open() creates a file object used to read or write a file. The with statement
is recommended because it closes the file automatically when the block
finishes.

Run:  python 08_01_open_a_file.py

Expected output:
    Python file practice
"""

with open("class_notes.txt", "w") as file:  # Open/use a managed resource; close it automatically afterward
    file.write("Python file practice")  # Call this method to perform the operation

with open("class_notes.txt", "r") as file:  # Open/use a managed resource; close it automatically afterward
    content = file.read()  # Assign a value to content
print(content)  # Display this value in the output
