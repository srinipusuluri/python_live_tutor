r"""Python Zero-to-Practice | 05 Data structures | Lesson 04: Dictionary

A dictionary stores key-value pairs. Keys are unique and are used to look up
values. Dictionaries are mutable and are commonly used for structured records.

Run:  python 05_04_dictionary.py

Expected output:
    Maya
    Not provided
    {'name': 'Maya', 'age': 16, 'grade': 'A'}
"""

student = {"name": "Maya", "age": 16}  # Assign a value to student
student["grade"] = "A"  # Assign a value to student["grade"]
print(student["name"])  # Display this value in the output
print(student.get("city", "Not provided"))  # Display this value in the output
print(student)  # Display this value in the output
