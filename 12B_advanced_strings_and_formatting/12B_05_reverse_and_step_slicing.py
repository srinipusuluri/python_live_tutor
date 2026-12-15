r"""Python Zero-to-Practice | 12B Advanced strings & formatting | Lesson 05: Reverse & Step Slicing

Slicing uses [start:stop:step]. A step of -1 walks backwards, so text[::-1]
reverses a sequence.

Run:  python 12B_05_reverse_and_step_slicing.py

Expected output:
    nohtyP
    Pto
    yth
    True
    [5, 3, 1]
"""

text = "Python"
print(text[::-1])       # reverse
print(text[::2])        # every second letter
print(text[1:4])        # index 1 up to (not including) 4

def is_palindrome(word):
    clean = word.lower().replace(" ", "")
    return clean == clean[::-1]

print(is_palindrome("Never odd or even"))
print([1, 2, 3, 4, 5][::-2])
