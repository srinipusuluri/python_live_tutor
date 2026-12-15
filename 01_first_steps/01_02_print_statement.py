r"""Python Zero-to-Practice | 01 First steps | Lesson 02: print() statement

print() displays information in the output area. It can display text, numbers,
True/False, lists, variables and several values together. Text is placed
inside quotation marks. Use sep and end to control the layout, and an f-string
(f"...{variable}...") to put values inside a sentence.

Run:  python 01_02_print_statement.py

Expected output:
    Welcome to Python!
    15
    3.14
    True
    None
    Hello Maya
    Name: Maya Age: 16
    [1, 2, 3]
    {'city': 'Dallas'}
    a-b-c
    Loading...done

    Line 1
    Line 2
    Tab	separated
    He said "hi"
    Hello Maya, you are 16 years old.
    Next year you will be 17
    Price: 19.50
    MAYA scored 92%
"""

# 1. Different types of values
print("Welcome to Python!")  # A string (text) goes inside quotes
print(10 + 5)  # A number: Python calculates 10 + 5 first, then prints 15
print(3.14)  # A decimal number (float)
print(True)  # A Boolean value (True or False)
print(None)  # None means "no value"

# 2. Variables and several values at once
name = "Maya"  # Assign a value to name
age = 16  # Assign a value to age
print("Hello", name)  # Values separated by commas get a space between them
print("Name:", name, "Age:", age)  # Mix text and variables in one print()

# 3. Collections print as they are written
print([1, 2, 3])  # A list
print({"city": "Dallas"})  # A dictionary

# 4. Control the layout with sep and end
print("a", "b", "c", sep="-")  # sep changes the separator (default is a space)
print("Loading", end="...")  # end changes what comes after the text (default is a new line)
print("done")  # Continues on the same line because of end="..."
print()  # An empty print() adds a blank line
print("Line 1\nLine 2")  # \n starts a new line inside text
print("Tab\tseparated")  # \t inserts a tab
print('He said "hi"')  # Single quotes let you use double quotes inside the text

# 5. f-strings (formatted strings): write f before the quotes, variables go inside { }
print(f"Hello {name}, you are {age} years old.")  # {name} and {age} are replaced by their values
print(f"Next year you will be {age + 1}")  # You can calculate inside { }
price = 19.5  # A decimal number
print(f"Price: {price:.2f}")  # :.2f shows exactly 2 decimal places
print(f"{name.upper()} scored {92/100:.0%}")  # Call methods and format percentages too
