r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 08: Class methods

A class method receives the class as its first argument, conventionally cls.
Decorate it with @classmethod. It is useful for alternate constructors and
behavior that operates on class-level data.

Run:  python 07_08_class_methods.py

Expected output:
    Python Academy
"""

class Student:  # Define a class (a blueprint for objects)
    school = "AI Academy"  # Assign a value to school

    @classmethod  # Apply this decorator to the definition below
    def change_school(cls, new_name):  # Define a reusable function or method
        cls.school = new_name  # Assign a value to cls.school

Student.change_school("Python Academy")  # Call this method to perform the operation
print(Student.school)  # Display this value in the output
