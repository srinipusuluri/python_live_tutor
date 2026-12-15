r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 12: Memory Management

Python frees objects automatically when nothing refers to them (reference
counting), and the garbage collector also cleans up reference cycles.
Variables are references, so two names can point to the same object.

Run:  python 12E_12_memory_management.py

Expected output:
    [1, 2, 3, 4] True
    [1, 2, 3, 4] [1, 2, 3, 4, 5]
    True
    True
"""

import gc, weakref, copy

a = [1, 2, 3]
b = a                    # same object, two names
b.append(4)
print(a, a is b)

c = copy.deepcopy(a)     # independent copy
c.append(5)
print(a, c)

class Node:
    pass

n = Node()
ref = weakref.ref(n)     # a reference that does not keep n alive
print(ref() is n)
del n                    # last strong reference removed
gc.collect()
print(ref() is None)
