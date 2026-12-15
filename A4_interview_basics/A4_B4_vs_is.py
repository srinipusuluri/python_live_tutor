r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B4: B4. == vs is

❓ Interview question: What is the difference between == and is?  ✅ Answer: ==
compares values (are they equal?). is compares identity (are they the exact
same object in memory?). Use == for values and is for None checks, for example
x is None.

Run:  python A4_B4_vs_is.py

Expected output:
    True
    False
    True
    True
    True
"""

a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)      # True: same values
print(a is b)      # False: two different lists
print(a is c)      # True: same object

value = None
print(value is None)
print(id(a) == id(c))
