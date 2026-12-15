r"""Python Zero-to-Practice | 05 Data structures | Lesson 01: List

A list is an ordered, mutable collection. It can contain repeated values and
different data types. Use square brackets and access items by their zero-based
index.

Run:  python 05_01_list.py

Expected output:
    ['apple', 'blueberry', 'mango', 'orange']
    First: apple
"""

fruits = ["apple", "banana", "mango"]  # Assign a value to fruits
fruits.append("orange")  # Call this method to perform the operation
fruits[1] = "blueberry"  # Assign a value to fruits[1]
print(fruits)  # Display this value in the output
print("First:", fruits[0])  # Display this value in the output
