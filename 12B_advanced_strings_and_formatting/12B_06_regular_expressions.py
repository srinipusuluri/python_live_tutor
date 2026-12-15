r"""Python Zero-to-Practice | 12B Advanced strings & formatting | Lesson 06: Regular Expressions

The re module finds and transforms text patterns. re.findall returns all
matches, re.sub replaces them and groups capture parts of a match.

Run:  python 12B_06_regular_expressions.py

Expected output:
    ['ana@example.com', 'bob@test.org']
    ['214-555-0199']
    214 0199
    Card ####
"""

import re

text = "Contact: ana@example.com, bob@test.org | Phone: 214-555-0199"
print(re.findall(r"[\w.]+@[\w.]+\.\w+", text))      # emails
print(re.findall(r"\d{3}-\d{3}-\d{4}", text))       # phone numbers

m = re.search(r"(\d{3})-(\d{3})-(\d{4})", text)      # groups
print(m.group(1), m.group(3))

print(re.sub(r"\d", "#", "Card 1234"))                # mask digits
