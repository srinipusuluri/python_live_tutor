r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B7: B7. Truthy and falsy values

❓ Interview question: What are truthy and falsy values in Python?  ✅ Answer:
Every object has a truth value. Falsy values are False, None, zero (0, 0.0),
and empty containers or strings ('', [], {}, set(), ()). Almost everything
else is truthy. That is why you can write 'if items:' instead of 'if
len(items) > 0'.

Run:  python A4_B7_truthy_and_falsy_values.py

Expected output:
    0 -> False
    1 -> True
    '' -> False
    'a' -> True
    [] -> False
    [0] -> True
    None -> False
    0.0 -> False
    Guest
"""

for value in [0, 1, "", "a", [], [0], None, 0.0]:
    print(repr(value), "->", bool(value))

name = ""
print(name or "Guest")            # 'or' returns the first truthy value
