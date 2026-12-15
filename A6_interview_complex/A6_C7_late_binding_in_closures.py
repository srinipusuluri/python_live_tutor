r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C7: C7. Late binding in closures

❓ Interview question: Why does [lambda: i for i in range(3)] return 2, 2, 2?
How do you fix it?  ✅ Answer: A closure remembers the variable i, not its
value at creation time. All three lambdas read i after the loop ends, when it
equals 2. Fix it by binding the current value as a default argument (lambda
i=i: i) or by using functools.partial or a factory function.

Run:  python A6_C7_late_binding_in_closures.py

Expected output:
    [2, 2, 2]
    [0, 1, 2]
    [0, 1, 2]
"""

funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])              # [2, 2, 2]

fixed = [lambda i=i: i for i in range(3)]
print([f() for f in fixed])              # [0, 1, 2]

def make(i):                             # factory function also works
    return lambda: i

print([make(i)() for i in range(3)])
