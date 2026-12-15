r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B7: B7. Use dataclasses for data containers

✅ Best practice: when a class mostly stores data, use @dataclass. Python
writes __init__, __repr__ and __eq__ for you, so there is less code to
maintain and fewer mistakes.  Use frozen=True for values that should not
change, and field(default_factory=list) for list defaults.

Run:  python A8_B7_use_dataclasses_for_data_containers.py

Expected output:
    Point(x=2, y=3)
    True
    Student(name='Asha', grade=1, courses=['Python'])
    Cannot change a frozen dataclass: FrozenInstanceError
"""

from dataclasses import dataclass, field

@dataclass(frozen=True)
class Point:
    x: float
    y: float

@dataclass
class Student:
    name: str
    grade: int = 1
    courses: list[str] = field(default_factory=list)   # safe list default

p = Point(2, 3)
print(p)
print(p == Point(2, 3))

s = Student("Asha")
s.courses.append("Python")
print(s)

try:
    p.x = 10
except Exception as error:
    print("Cannot change a frozen dataclass:", type(error).__name__)
