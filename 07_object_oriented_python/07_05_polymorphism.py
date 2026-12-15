r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 05: Polymorphism

Polymorphism means different object types can respond to the same method call
in their own way. Python often supports this through method overriding and
duck typing.

Run:  python 07_05_polymorphism.py

Expected output:
    Meow
    Woof
"""

class Cat:  # Define a class (a blueprint for objects)
    def speak(self):  # Define a reusable function or method
        return "Meow"  # Send this result back to the caller

class Dog:  # Define a class (a blueprint for objects)
    def speak(self):  # Define a reusable function or method
        return "Woof"  # Send this result back to the caller

for animal in [Cat(), Dog()]:  # Repeat this block for each item in the iterable
    print(animal.speak())  # Display this value in the output
