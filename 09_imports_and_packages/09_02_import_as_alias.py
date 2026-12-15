r"""Python Zero-to-Practice | 09 Imports & packages | Lesson 02: import as (alias)

The as keyword gives an imported module or object a shorter local name.
Aliases are common in data science, such as import numpy as np and import
pandas as pd.

Run:  python 09_02_import_as_alias.py

Expected output:
    120
    9.0
"""

import math as m  # Import the module so its tools are available
print(m.factorial(5))  # Display this value in the output
print(round(m.sqrt(81), 1))  # Display this value in the output
