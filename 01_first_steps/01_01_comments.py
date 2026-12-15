r"""Python Zero-to-Practice | 01 First steps | Lesson 01: Comments

Comments are notes for humans. Python ignores them while executing your
program. Use # for a single-line comment. For a longer note, either start
every line with # or wrap the text in triple quotes ('''...''', or the same
with double quotes). Clear comments explain why a step exists, not merely
repeat the code.

Run:  python 01_01_comments.py

Expected output:
    Hello, Python!
    Comments never change the output
"""

# A single-line comment starts with # and runs to the end of the line
print("Hello, Python!")  # A comment can also sit at the end of a code line

# Python has no special multi-line comment symbol. Two common ways:
# 1) Put # at the start of every line
# This is line 1 of a longer note
# This is line 2 of the same note

# 2) Wrap the text in triple quotes: ''' ... ''' (or """ ... """)
'''
This is a multi-line comment written with triple single quotes.
It can span as many lines as you like.
Python reads it as plain text and does nothing with it.
'''

"""
Triple double quotes work in exactly the same way.
Use them for longer notes or to describe what a program does.
"""

print("Comments never change the output")  # Only this line and the first print() run
