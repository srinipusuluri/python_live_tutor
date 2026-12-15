r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C4: C4. Descriptors and @property

❓ Interview question: How does @property work internally? What is a
descriptor?  ✅ Answer: A descriptor is an object that defines __get__, and
optionally __set__ or __delete__, and is stored as a class attribute. Python
calls these methods when the attribute is accessed. property, classmethod,
staticmethod and methods themselves are implemented with descriptors. Writing
your own lets you reuse validation logic across many attributes.

Run:  python A6_C4_descriptors_and_property.py

Expected output:
    10
    Error: must be positive
"""

class Positive:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name
    def __get__(self, obj, owner):
        return getattr(obj, self.private_name)
    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError("must be positive")
        setattr(obj, self.private_name, value)

class Product:
    price = Positive()          # reusable validation
    def __init__(self, price):
        self.price = price

p = Product(10)
print(p.price)
try:
    p.price = -1
except ValueError as err:
    print("Error:", err)
