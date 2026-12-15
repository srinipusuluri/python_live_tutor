r"""Python Zero-to-Practice | 12F Design patterns | Lesson 01: Singleton

Singleton is a creational pattern that makes sure a class has only one
instance, shared by the whole program.

Run:  python 12F_01_singleton.py

Expected output:
    True
    light
"""

class Settings:
    _instance = None                    # the single stored object

    def __new__(cls):                   # runs before __init__ and creates the object
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.theme = "dark"
        return cls._instance            # always hand back the same object

a = Settings()
b = Settings()
a.theme = "light"                       # change it through one name
print(a is b)                           # both names point to one object
print(b.theme)
