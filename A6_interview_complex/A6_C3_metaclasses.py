r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C3: C3. Metaclasses

❓ Interview question: What is a metaclass?  ✅ Answer: Classes are objects too,
and a metaclass is the class of a class. By default it is type. Metaclasses
let you customize class creation, for example to register plugins or enforce
rules. They are powerful but rarely needed; class decorators and
__init_subclass__ are simpler alternatives.

Run:  python A6_C3_metaclasses.py

Expected output:
    Woof type
    True
"""

Dog = type("Dog", (object,), {"sound": "Woof", "speak": lambda self: self.sound})
print(Dog().speak(), type(Dog).__name__)

class Meta(type):
    def __new__(mcs, name, bases, namespace):
        namespace["registered"] = True      # add something to every class
        return super().__new__(mcs, name, bases, namespace)

class Plugin(metaclass=Meta):
    pass

print(Plugin.registered)
