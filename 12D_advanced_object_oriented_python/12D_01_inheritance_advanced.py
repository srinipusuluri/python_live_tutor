r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 01: Inheritance (advanced)

A child class can extend a parent and call the parent's code with super(). Use
it to share behavior while adding specialised features.

Run:  python 12D_01_inheritance_advanced.py

Expected output:
    Sam earns 90000 and manages 2 people
    True
"""

class Employee:                              # define the parent class
    def __init__(self, name, salary):        # runs when an Employee is created
        self.name = name                     # store the name on this object
        self.salary = salary                 # store the salary on this object
    def describe(self):                      # method that children inherit
        return f"{self.name} earns {self.salary}"  # build a sentence from the data

class Manager(Employee):                     # Manager inherits from Employee
    def __init__(self, name, salary, team):  # Manager also needs a team
        super().__init__(name, salary)       # reuse the parent's setup
        self.team = team                     # add the new attribute
    def describe(self):                      # override the parent method
        return super().describe() + f" and manages {len(self.team)} people"  # parent's sentence + extra detail

m = Manager("Sam", 90000, ["Ana", "Bo"])     # create a Manager with 2 people
print(m.describe())                          # runs Manager's describe()
print(isinstance(m, Employee))               # True: a Manager is an Employee
