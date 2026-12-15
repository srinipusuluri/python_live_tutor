r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 07: Abstraction

Abstraction exposes the essential operations while hiding implementation
details. Python's abc module provides ABC and abstractmethod for defining
abstract base classes.

Run:  python 07_07_abstraction.py

Expected output:
    16
"""

from abc import ABC, abstractmethod  # Import selected names from this module

class Shape(ABC):  # Define a class (a blueprint for objects)
    @abstractmethod  # Apply this decorator to the definition below
    def area(self):  # Define a reusable function or method
        pass  # Placeholder statement; intentionally does nothing

class Square(Shape):  # Define a class (a blueprint for objects)
    def __init__(self, side):  # Define a reusable function or method
        self.side = side  # Assign a value to self.side
    def area(self):  # Define a reusable function or method
        return self.side ** 2  # Send this result back to the caller

print(Square(4).area())  # Display this value in the output
