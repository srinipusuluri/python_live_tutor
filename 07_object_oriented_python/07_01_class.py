r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 01: Class

A class is a blueprint for creating objects. It groups data (attributes) and
behavior (methods) into one reusable design. Define a class with the class
keyword.

Run:  python 07_01_class.py

Expected output:
    AI Academy
    Maya
    16
"""

class Student:  # Define a class (a blueprint for objects)
    # A simple class definition
    school = "AI Academy"  # Class attribute shared by every student
    name = "Maya"  # Default student name
    age = 16  # Default student age

student1 = Student()  # Create an object from the class
print(student1.school)  # Display the school
print(student1.name)  # Display the name
print(student1.age)  # Display the age
