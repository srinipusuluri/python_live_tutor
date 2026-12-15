r"""Python Zero-to-Practice | 02 Input & decisions | Lesson 03: Conditional statements

Conditional statements let a program choose which block to run. if checks the
first condition, elif checks another if the earlier ones were False, and else
handles everything left. Combine conditions with and, or, and not.

Run:  python 02_03_conditional_statements.py

Expected output:
    Grade B
    Entry allowed
    Weekday: True
"""

score = 82
if score >= 90:  # Runs when the first condition is True
    print("Grade A")
elif score >= 70:  # Checked only if the condition above was False
    print("Grade B")
else:  # Runs when no condition matched
    print("Keep practicing")

age = 20
has_id = True
if age >= 18 and has_id:  # and: both sides must be True
    print("Entry allowed")
else:
    print("Entry not allowed")

is_weekend = False
print("Weekday:", not is_weekend)  # not reverses True/False
