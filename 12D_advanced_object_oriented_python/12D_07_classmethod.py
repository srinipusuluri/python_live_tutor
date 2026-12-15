r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 07: @classmethod

A class method receives the class (cls) as its first argument. It is mostly
used for alternative constructors that create objects from different input
formats.

Run:  python 12D_07_classmethod.py

Expected output:
    Maya 16
    Leo 16
"""

class Person:                               # class with two extra constructors
    def __init__(self, name, age):          # normal constructor
        self.name, self.age = name, age     # store both values at once

    @classmethod                            # receives the class, not an object
    def from_string(cls, text):             # build a Person from "name, age"
        name, age = text.split(",")         # split the text at the comma
        return cls(name.strip(), int(age))  # clean up, convert, then create

    @classmethod                            # a second class method
    def from_birth_year(cls, name, year, current=2026):  # build a Person from a birth year
        return cls(name, current - year)    # age = current year - birth year

p1 = Person.from_string("Maya, 16")         # create from a string
p2 = Person.from_birth_year("Leo", 2010)    # create from a birth year
print(p1.name, p1.age)                      # prints Maya 16
print(p2.name, p2.age)                      # prints Leo 16
