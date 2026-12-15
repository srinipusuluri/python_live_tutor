r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I9: I9. Scope and LEGB

❓ Interview question: Explain variable scope and the LEGB rule.  ✅ Answer:
Python looks up names in this order: Local, Enclosing function, Global
(module), Built-in (LEGB). Assigning to a name inside a function makes it
local unless you declare it global or nonlocal. Prefer passing values and
returning results over changing globals.

Run:  python A5_I9_scope_and_legb.py

Expected output:
    changed by inner global
    2
    2
"""

x = "global"

def outer():
    x = "enclosing"
    def inner():
        nonlocal x
        x = "changed by inner"
    inner()
    return x

print(outer(), x)

counter = 0
def bump():
    global counter
    counter += 1

bump()
bump()
print(counter)
print(len([1, 2]))       # len comes from the built-in scope
