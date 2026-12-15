r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C5: C5. Garbage collection

❓ Interview question: How does Python manage memory and garbage collection?  ✅
Answer: CPython uses reference counting: an object is freed as soon as nothing
refers to it. Reference counting cannot free reference cycles (objects that
refer to each other), so a cyclic garbage collector runs periodically to find
and free them. weakref lets you refer to an object without keeping it alive.

Run:  python A6_C5_garbage_collection.py

Expected output:
    still alive after del: True
    freed after collect:   True
"""

import gc
import weakref

gc.disable()                     # make the demo predictable

class Node:
    def __init__(self):
        self.other = None

a, b = Node(), Node()
a.other, b.other = b, a          # reference cycle
ref = weakref.ref(a)
del a, b

print("still alive after del:", ref() is not None)   # cycle keeps them alive
gc.collect()
print("freed after collect:  ", ref() is None)
gc.enable()
