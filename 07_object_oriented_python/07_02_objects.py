r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 02: Objects

An object is an instance of a class. Each object can hold its own attribute
values and use the methods defined by its class.

Run:  python 07_02_objects.py

Expected output:
    Maya 16
    Arun 17
"""

class Student:  # Define a class (a blueprint for objects)
    pass  # Placeholder statement; intentionally does nothing

student1 = Student()  # Assign a value to student1
student2 = Student()  # Assign a value to student2
student1.name = "Maya"  # Assign a value to student1.name
student2.name = "Arun"  # Assign a value to student2.name
student1.age = 16  # Each object stores its own age
student2.age = 17
print(student1.name, student1.age)  # Display name and age
print(student2.name, student2.age)  # Display name and age
