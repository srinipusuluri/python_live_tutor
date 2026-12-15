r"""Python Zero-to-Practice | A5 Interview Q&A: Intermediate | Lesson I8: I8. Instance, class and static methods

❓ Interview question: What is the difference between an instance method, a
class method and a static method?  ✅ Answer: An instance method receives self
and works with one object. A class method (@classmethod) receives cls and
works with the class, often as an alternative constructor. A static method
(@staticmethod) receives neither and is just a function placed inside the
class for organization.

Run:  python A5_I8_instance_class_and_static_methods.py

Expected output:
    8-inch pizza False 1
"""

class Pizza:
    count = 0
    def __init__(self, size):
        self.size = size
        Pizza.count += 1
    def describe(self):                  # instance method
        return f"{self.size}-inch pizza"
    @classmethod
    def small(cls):                      # alternative constructor
        return cls(8)
    @staticmethod
    def is_valid_size(n):                # utility, needs no object
        return 6 <= n <= 18

p = Pizza.small()
print(p.describe(), Pizza.is_valid_size(20), Pizza.count)
