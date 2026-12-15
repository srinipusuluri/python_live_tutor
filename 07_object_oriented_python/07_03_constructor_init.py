r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 03: Constructor: __init__

__init__ is the initializer method Python calls after creating a new instance.
It commonly assigns starting values to the object's attributes. The first
parameter is conventionally named self.

Run:  python 07_03_constructor_init.py

Expected output:
    Maya 16
"""

class Student:  # Define a class (a blueprint for objects)
    def __init__(self, name, age):  # Define a reusable function or method
        self.name = name  # Save name on this object
        self.age = age  # Assign a value to self.age

student = Student("Maya", 16)  # Assign a value to student
print(student.name, student.age)  # Display this value in the output
