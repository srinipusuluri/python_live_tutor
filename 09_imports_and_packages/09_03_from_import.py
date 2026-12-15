r"""Python Zero-to-Practice | 09 Imports & packages | Lesson 03: from … import

from module import name brings a selected function, class or value into the
current namespace. You can then use it without prefixing the module name.

Run:  python 09_03_from_import.py

Expected output:
    7.0
    5
"""

from math import sqrt, ceil  # Import selected names from this module
print(sqrt(49))  # Display this value in the output
print(ceil(4.2))  # Display this value in the output
