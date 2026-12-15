r"""Python Zero-to-Practice | 03 Loops & control | Lesson 05: pass

pass is a placeholder statement. It does nothing when executed, but it allows
you to write a syntactically valid empty block while planning or building
code.

Run:  python 03_05_pass.py

Expected output:
    0
    1
    2
"""

for number in range(3):  # Repeat this block for each item in the iterable
    if number == 1:  # Check a condition; run the indented block when true
        pass  # TODO: add logic later
    print(number)  # Display this value in the output
