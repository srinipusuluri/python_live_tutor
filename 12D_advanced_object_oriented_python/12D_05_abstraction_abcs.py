r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 05: Abstraction (ABCs)

An abstract base class (ABC) defines methods that every subclass must
implement. You cannot create an object from the abstract class itself.

Run:  python 12D_05_abstraction_abcs.py

Expected output:
    12
    Error: Can't instantiate abstract class Shape without an implementation for abstract method 'area'
"""

from abc import ABC, abstractmethod  # tools for abstract classes

class Shape(ABC):                    # abstract base class: a contract
    @abstractmethod                  # subclasses must provide this
    def area(self):                  # method name only, no real logic
        ...                          # ... is an empty placeholder

class Rectangle(Shape):              # a concrete kind of Shape
    def __init__(self, w, h):        # take width and height
        self.w, self.h = w, h        # store both values
    def area(self):                  # fulfil the area() contract
        return self.w * self.h       # width times height

print(Rectangle(3, 4).area())        # 3 * 4 = 12

try:                                 # try something not allowed
    Shape()                          # abstract class: no objects
except TypeError as err:             # catch the error Python raises
    print("Error:", err)             # show why it failed
