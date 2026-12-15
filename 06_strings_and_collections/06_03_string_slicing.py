r"""Python Zero-to-Practice | 06 Strings & collections | Lesson 03: String slicing

Slicing extracts part of a sequence using [start:stop:step]. The start is
included and stop is excluded. Negative indexes count from the end.

Run:  python 06_03_string_slicing.py

Expected output:
    PYT
    THON
    HON
    NOHTYP
"""

word = "PYTHON"  # Assign a value to word
print(word[0:3])  # Display this value in the output
print(word[2:])  # Display this value in the output
print(word[-3:])  # Display this value in the output
print(word[::-1])  # Display this value in the output
