r"""Python Zero-to-Practice | 12B Advanced strings & formatting | Lesson 03: Raw Strings

A raw string starts with r and treats backslashes as normal characters. It is
ideal for Windows paths and regular expressions.

Run:  python 12B_03_raw_strings.py

Expected output:
    10 12
    C:\new\table
    ['42', '7']
"""

normal = "C:\new\table"      # \n and \t become special characters!
raw = r"C:\new\table"        # backslashes stay as typed
print(len(normal), len(raw))
print(raw)

import re
print(re.findall(r"\d+", "Room 42, floor 7"))   # raw string keeps \d intact
