r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C10: C10. __eq__ and __hash__

❓ Interview question: How do __eq__ and __hash__ work together? When can an
object be a dictionary key?  ✅ Answer: Hashable objects have a __hash__ that
never changes and equal objects must have equal hashes. If you define __eq__
without __hash__, Python sets __hash__ to None and the class becomes
unhashable. To use objects as dict keys or set members, define both based on
the same immutable fields.

Run:  python A6_C10_eq_and_hash.py

Expected output:
    True
    1
    Error: unhashable type: 'Bad'
"""

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __eq__(self, other):
        return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)
    def __hash__(self):
        return hash((self.x, self.y))

seen = {Point(1, 2)}
print(Point(1, 2) in seen)
print(len({Point(1, 2), Point(1, 2)}))      # duplicates collapse

class Bad:
    def __eq__(self, other):
        return True                          # no __hash__ -> unhashable

try:
    {Bad()}
except TypeError as err:
    print("Error:", err)
