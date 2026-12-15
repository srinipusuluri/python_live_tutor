r"""Python Zero-to-Practice | 09 Imports & packages | Lesson 05: import *

from module import * imports names that the module exposes for star imports.
It can make code shorter, but it may overwrite existing names and make it
unclear where a name came from.

Run:  python 09_05_import.py

Expected output:
    3.14
    4.0
"""

# Demonstration of the recommended explicit style:
from math import pi, sqrt  # Import selected names from this module
print(round(pi, 2))  # Display this value in the output
print(sqrt(16))  # Display this value in the output
