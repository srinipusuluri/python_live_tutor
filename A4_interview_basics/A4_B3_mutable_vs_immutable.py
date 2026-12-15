r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B3: B3. Mutable vs immutable

❓ Interview question: What are mutable and immutable types? Give examples.  ✅
Answer: Mutable objects can be changed in place (list, dict, set). Immutable
objects cannot (int, float, str, tuple, frozenset, bool). Assigning to an
immutable value creates a new object. Mutable objects passed to functions can
be changed by the function.

Run:  python A4_B3_mutable_vs_immutable.py

Expected output:
    hi hi!
    [1, 2, 3] [1, 2, 3] True
    ['new']
"""

a = "hi"
b = a
b += "!"                  # creates a NEW string; a is unchanged
print(a, b)

x = [1, 2]
y = x                     # same list, two names
y.append(3)
print(x, y, x is y)

def add_item(bucket):
    bucket.append("new")  # changes the caller's list

data = []
add_item(data)
print(data)
