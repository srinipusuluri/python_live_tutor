r"""Python Zero-to-Practice | 01 First steps | Lesson 04: Data types

A data type describes what kind of value an object represents. Common beginner
types include int (whole numbers), float (decimal numbers), str (text), bool
(True or False), and NoneType (no value).

Run:  python 01_04_data_types.py

Expected output:
    <class 'int'>
    <class 'float'>
    <class 'str'>
    <class 'bool'>
    <class 'NoneType'>
"""

age = 16             # int: built-in class for whole numbers
price = 19.99        # float: built-in class for decimal numbers
name = "Maya"        # str: built-in class for text
is_student = True   # bool: built-in class for True or False
nothing = None       # NoneType: represents the absence of a value
print(type(age))     # type(): built-in function that reports an object type
print(type(price))  # Display this value in the output
print(type(name))  # Display this value in the output
print(type(is_student))  # Display this value in the output
print(type(nothing))  # Display this value in the output
