r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 10: Design Patterns

Design patterns are proven solutions to common design problems. A Factory
creates objects without exposing the creation logic, and a Singleton makes
sure only one instance exists.

Run:  python 12E_10_design_patterns.py

Expected output:
    Meow
    True True
"""

class Dog:
    def speak(self): return "Woof"
class Cat:
    def speak(self): return "Meow"

def animal_factory(kind):                    # Factory
    animals = {"dog": Dog, "cat": Cat}
    return animals[kind]()

print(animal_factory("cat").speak())

class Settings:                              # Singleton
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.debug = False
        return cls._instance

a, b = Settings(), Settings()
a.debug = True
print(b.debug, a is b)
