r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R2: R2. Remove duplicates

❓ Interview question: How do you remove duplicates from a list while keeping
the original order?  ✅ Answer: A plain set() removes duplicates but loses
order. Since dictionaries keep insertion order, dict.fromkeys(items) removes
duplicates and preserves the first occurrence of each. A loop with a 'seen'
set is the explicit alternative and also works for unhashable keys via a key
function.

Run:  python A7_R2_remove_duplicates.py

Expected output:
    ['b', 'a', 'c']
    ['b', 'a', 'c']
    True
"""

items = ["b", "a", "b", "c", "a"]

print(list(dict.fromkeys(items)))

seen = set()
result = []
for item in items:
    if item not in seen:
        seen.add(item)
        result.append(item)
print(result)
print(set(items) == set(result))
