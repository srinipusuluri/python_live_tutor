r"""Python Zero-to-Practice | 12F Design patterns | Lesson 11: Template Method

Template Method is a behavioral pattern where a parent class fixes the order
of the steps and child classes fill in the details.

Run:  python 12F_11_template_method.py

Expected output:
    === Report ===
    Sales: 120 units
    === End ===
    === Report ===
    Staff: 8 people
    === End ===
"""

from abc import ABC, abstractmethod

class Report(ABC):
    def build(self):                    # the template: fixed order of steps
        print("=== Report ===")
        print(self.body())
        print("=== End ===")

    @abstractmethod
    def body(self):                     # each subclass must supply this step
        ...

class SalesReport(Report):
    def body(self):
        return "Sales: 120 units"

class StaffReport(Report):
    def body(self):
        return "Staff: 8 people"

SalesReport().build()
StaffReport().build()
