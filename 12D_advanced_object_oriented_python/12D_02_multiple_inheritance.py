r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 02: Multiple Inheritance

A class can inherit from several parents. Python decides which method to use
with the Method Resolution Order (MRO), shown in ClassName.__mro__.

Run:  python 12D_02_multiple_inheritance.py

Expected output:
    walks
    dives
    ['Duck', 'Walker', 'Swimmer', 'object']
"""

class Walker:                              # first parent class
    def move(self):                        # a method named move
        return "walks"                     # Walker's version of move

class Swimmer:                             # second parent class
    def move(self):                        # same method name as Walker
        return "swims"                     # Swimmer's version of move
    def dive(self):                        # a method only Swimmer has
        return "dives"                     # give back the text "dives"

class Duck(Walker, Swimmer):               # two parents; Walker comes first
    pass                                   # no new code needed here

d = Duck()                                 # create a Duck object
print(d.move())                            # Walker wins: it is listed first
print(d.dive())                            # not in Walker, found in Swimmer
print([c.__name__ for c in Duck.__mro__])  # show the search order (MRO)
