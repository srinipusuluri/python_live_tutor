r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B8: B8. Are strings mutable?

❓ Interview question: Are strings mutable? How do you change a string?  ✅
Answer: No, strings are immutable. Operations such as replace(), upper() or
slicing return a new string and leave the original unchanged. To build text
efficiently, collect pieces in a list and use ''.join().

Run:  python A4_B8_are_strings_mutable.py

Expected output:
    Error: 'str' object does not support item assignment
    python Python
    ['a', 'b ', 'c']
    2026-12-09
"""

s = "python"
try:
    s[0] = "P"
except TypeError as err:
    print("Error:", err)

print(s, s.capitalize())                  # original unchanged
print(" a,b ,c ".strip().split(","))
print("-".join(["2026", "12", "09"]))
