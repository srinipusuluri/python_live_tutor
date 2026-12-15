r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 06: Dictionary Comprehension

A dictionary comprehension builds a dict from an iterable: {key: value for
item in iterable}.

Run:  python 12A_06_dictionary_comprehension.py

Expected output:
    {1: 1, 2: 4, 3: 9, 4: 16}
    {'python': 6, 'code': 4, 'ai': 2}
    {'apple': 5, 'kiwi': 12}
    {1: 'a', 2: 'b'}
"""

nums = [1, 2, 3, 4]
print({x: x * x for x in nums})

words = ["python", "code", "ai"]
print({w: len(w) for w in words})

stock = {"apple": 5, "pear": 0, "kiwi": 12}
print({item: qty for item, qty in stock.items() if qty > 0})  # in-stock only

print({v: k for k, v in {"a": 1, "b": 2}.items()})            # invert a dict
