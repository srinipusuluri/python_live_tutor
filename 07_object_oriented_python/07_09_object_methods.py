r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 09: Object methods

An instance method is defined inside a class and receives the current instance
as self. It can read or update that object's attributes. This is the most
common method type.

Run:  python 07_09_object_methods.py

Expected output:
    My name is Maya
"""

class Student:  # Define a class (a blueprint for objects)
    def __init__(self, name):  # Define a reusable function or method
        self.name = name  # Assign a value to self.name
    def introduce(self):  # Define a reusable function or method
        return f"My name is {self.name}"  # Send this result back to the caller

student = Student("Maya")  # Assign a value to student
print(student.introduce())  # Display this value in the output
