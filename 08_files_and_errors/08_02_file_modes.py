r"""Python Zero-to-Practice | 08 Files & errors | Lesson 02: File modes

The mode controls what happens when a file is opened. Common modes: r reads, w
writes and replaces existing content, a appends, x creates a new file and
fails if it exists. Add b for binary or t for text.

Run:  python 08_02_file_modes.py

Expected output:
    First line
    Added with append
"""

with open("mode_demo.txt", "w") as f:  # Open/use a managed resource; close it automatically afterward
    f.write("First line\n")  # Write one line (w replaces old content)
with open("mode_demo.txt", "a") as f:  # Open/use a managed resource; close it automatically afterward
    f.write("Added with append\n")  # Add a line at the end (a keeps old content)
with open("mode_demo.txt", "r") as f:  # Open/use a managed resource; close it automatically afterward
    print(f.read())  # Display this value in the output
