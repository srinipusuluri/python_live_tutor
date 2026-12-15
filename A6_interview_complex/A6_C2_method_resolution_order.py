r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C2: C2. Method Resolution Order

❓ Interview question: What is the MRO and how does super() work with multiple
inheritance?  ✅ Answer: The Method Resolution Order is the order in which
Python searches classes for a method. It uses the C3 linearization, which
keeps each class before its parents and respects the order listed in the class
statement. super() does not mean 'the parent'; it means 'the next class in the
MRO', which is what makes cooperative multiple inheritance work in a diamond.

Run:  python A6_C2_method_resolution_order.py

Expected output:
    D > B > C > A
    ['D', 'B', 'C', 'A', 'object']
"""

class A:
    def hello(self):
        return "A"

class B(A):
    def hello(self):
        return "B > " + super().hello()

class C(A):
    def hello(self):
        return "C > " + super().hello()

class D(B, C):                               # diamond shape
    def hello(self):
        return "D > " + super().hello()

print(D().hello())
print([cls.__name__ for cls in D.__mro__])
