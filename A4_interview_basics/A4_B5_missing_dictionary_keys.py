r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B5: B5. Missing dictionary keys

❓ Interview question: How do you handle a key that may not exist in a
dictionary?  ✅ Answer: Use dict.get(key, default) to avoid a KeyError,
setdefault() to insert a default if the key is missing, or
collections.defaultdict to create values automatically. You can also check
with 'key in dict' or catch KeyError.

Run:  python A4_B5_missing_dictionary_keys.py

Expected output:
    None 0
    KeyError: 'pear'
    {'apple': 1.2, 'kiwi': 2.5}
    {'a': ['ant', 'ape'], 'b': ['bee']}
"""

from collections import defaultdict

prices = {"apple": 1.2}
print(prices.get("pear"), prices.get("pear", 0))
try:
    prices["pear"]
except KeyError as err:
    print("KeyError:", err)

prices.setdefault("kiwi", 2.5)
print(prices)

groups = defaultdict(list)                 # missing key -> empty list
for word in ["ant", "bee", "ape"]:
    groups[word[0]].append(word)
print(dict(groups))
