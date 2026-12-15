r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I5: I5. Mutable default argument

❓ Interview question: What is wrong with def add(item, bucket=[])?  ✅ Answer:
Default values are created once, when the function is defined, not on every
call. A mutable default such as a list is therefore shared between calls and
keeps growing. Use None as the default and create a new list inside the
function.

Run:  python A5_I5_mutable_default_argument.py

Expected output:
    [1, 2] [1, 2]
    [1] [2]
"""

def bad(item, bucket=[]):
    bucket.append(item)
    return bucket

print(bad(1), bad(2))        # the same list is reused

def good(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(good(1), good(2))
