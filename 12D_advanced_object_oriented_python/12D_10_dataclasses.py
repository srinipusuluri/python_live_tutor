r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 10: Dataclasses

@dataclass writes __init__, __repr__ and __eq__ for you from simple annotated
fields. It is perfect for classes that mainly hold data.

Run:  python 12D_10_dataclasses.py

Expected output:
    Student(name='Maya', grade=10, courses=['Python'])
    True
    {'name': 'Maya', 'grade': 10, 'courses': ['Python']}
    FrozenInstanceError
"""

from dataclasses import dataclass, field, asdict  # tools for data classes

@dataclass                                   # writes __init__, __repr__, __eq__
class Student:                               # a class that mainly holds data
    name: str                                # required field: text
    grade: int = 10                          # whole number, defaults to 10
    courses: list = field(default_factory=list)  # a new empty list per student

s = Student("Maya")                          # only the name is required
s.courses.append("Python")                   # add to this student's list
print(s)                                     # uses the generated __repr__
print(s == Student("Maya", 10, ["Python"]))  # uses the generated __eq__: True
print(asdict(s))                             # convert to a dictionary

@dataclass(frozen=True)                      # frozen means read-only
class Point:                                 # a simple point
    x: int                                   # x coordinate
    y: int                                   # y coordinate

p = Point(1, 2)                              # create the point (1, 2)
try:                                         # try to change it
    p.x = 5                                  # not allowed on a frozen object
except Exception as err:                     # catch the error
    print(type(err).__name__)                # prints FrozenInstanceError
