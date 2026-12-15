r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 07: Set Comprehension

A set comprehension works like a list comprehension but uses braces and keeps
only unique values.

Run:  python 12A_07_set_comprehension.py

Expected output:
    [1, 4, 9]
    ['gmail.com', 'outlook.com', 'yahoo.com']
"""

nums = [1, -1, 2, -2, 3]
print(sorted({x * x for x in nums}))   # -1 and 1 both give 1

emails = ["a@gmail.com", "b@yahoo.com", "c@gmail.com", "d@outlook.com"]
domains = {e.split("@")[1] for e in emails}
print(sorted(domains))
