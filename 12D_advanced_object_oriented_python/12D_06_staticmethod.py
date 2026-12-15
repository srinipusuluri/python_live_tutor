r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 06: @staticmethod

A static method belongs to the class's namespace but receives neither self nor
cls. Use it for helper logic that does not need the object.

Run:  python 12D_06_staticmethod.py

Expected output:
    True
    True
    False
"""

class Validator:               # groups related helper functions
    @staticmethod              # no self or cls needed
    def is_adult(age):         # only uses the value passed in
        return age >= 18       # True if 18 or older

    @staticmethod              # another static helper
    def is_valid_email(text):  # checks the text it receives
        return "@" in text and "." in text.split("@")[-1]  # needs "@" and a dot after it

print(Validator.is_adult(20))  # call on the class: True
print(Validator.is_valid_email("ana@example.com"))  # valid address: True
print(Validator.is_valid_email("not-an-email"))  # no "@" sign: False
