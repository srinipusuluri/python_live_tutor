r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 08: @property

@property turns a method into an attribute you read without parentheses. A
setter lets you validate values when they are assigned.

Run:  python 12D_08_property.py

Expected output:
    77.0
    212.0
    Error: Below absolute zero
"""

class Temperature:                         # temperature with validation
    def __init__(self, celsius):           # runs when the object is created
        self.celsius = celsius             # uses the setter below

    @property                              # read it like an attribute
    def celsius(self):                     # the getter method
        return self._celsius               # return the stored value

    @celsius.setter                        # runs on assignment (=)
    def celsius(self, value):              # receives the new value
        if value < -273.15:                # colder than absolute zero?
            raise ValueError("Below absolute zero")  # reject the bad value
        self._celsius = value              # save it in the real attribute

    @property                              # read-only: there is no setter
    def fahrenheit(self):                  # computed when you ask for it
        return self._celsius * 9 / 5 + 32  # convert Celsius to Fahrenheit

t = Temperature(25)                        # start at 25 degrees Celsius
print(t.fahrenheit)                        # no parentheses needed: 77.0
t.celsius = 100                            # calls the setter
print(t.fahrenheit)                        # recalculated: 212.0
try:                                       # try an impossible value
    t.celsius = -500                       # the setter rejects this
except ValueError as err:                  # catch the error
    print("Error:", err)                   # show the message
