r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I3: I3. Shallow vs deep copy

❓ Interview question: What is the difference between a shallow copy and a deep
copy?  ✅ Answer: A shallow copy creates a new outer container but reuses the
same inner objects. A deep copy recursively copies everything, so the result
is fully independent. The difference matters for nested mutable data such as a
list of lists.

Run:  python A5_I3_shallow_vs_deep_copy.py

Expected output:
    shallow: [1, 2, 99]
    deep:    [1, 2]
"""

import copy

original = [[1, 2], [3]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append(99)
print("shallow:", shallow[0])    # affected: shares the inner list
print("deep:   ", deep[0])       # independent
