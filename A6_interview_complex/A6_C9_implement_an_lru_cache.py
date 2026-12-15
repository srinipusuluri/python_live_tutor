r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C9: C9. Implement an LRU cache

❓ Interview question: How would you implement a Least Recently Used (LRU)
cache?  ✅ Answer: Keep items in order of use. collections.OrderedDict does
this well: move a key to the end whenever it is read or written, and when the
capacity is exceeded remove the item at the front (the least recently used).
Both get and put then run in O(1) time.

Run:  python A6_C9_implement_an_lru_cache.py

Expected output:
    -1 1 ['c', 'a']
"""

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)            # mark as most recently used
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)     # drop the least recently used

cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")
cache.put("c", 3)                             # evicts "b"
print(cache.get("b"), cache.get("a"), list(cache.data))
