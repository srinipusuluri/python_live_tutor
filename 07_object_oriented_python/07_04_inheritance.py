r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 04: Inheritance

Inheritance lets a child class reuse and extend a parent class. The child can
use inherited attributes and methods, add new behavior, or override a method.

Run:  python 07_04_inheritance.py

Expected output:
    Some sound
    Woof!
"""

class Animal:  # Define a class (a blueprint for objects)
    def speak(self):  # Define a reusable function or method
        print("Some sound")  # Display this value in the output

class Dog(Animal):  # Define a class (a blueprint for objects)
    def bark(self):  # Define a reusable function or method
        print("Woof!")  # Display this value in the output

dog = Dog()  # Assign a value to dog
dog.speak()  # Call this method to perform the operation
dog.bark()  # Call this method to perform the operation
