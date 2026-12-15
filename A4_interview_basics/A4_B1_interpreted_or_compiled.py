r"""Python Zero-to-Practice | A4 Interview Q&A: Basics | Lesson B1: B1. Interpreted or compiled?

❓ Interview question: Is Python an interpreted or a compiled language?  ✅
Answer: Both, in a sense. Python first compiles your source code into
bytecode, then the Python virtual machine interprets that bytecode. It is also
dynamically typed: a variable has no fixed type, the value does.

Run:  python A4_B1_interpreted_or_compiled.py

Expected output:
    int
    str
    code 3
"""

x = 10                      # x refers to an int
print(type(x).__name__)
x = "ten"                   # same name, now a str: dynamic typing
print(type(x).__name__)

code = compile("1 + 2", "<demo>", "eval")   # source text -> bytecode object
print(type(code).__name__, eval(code))
