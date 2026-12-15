r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 09: Enumerate

enumerate() gives you a counter and the item together while looping, so you do
not manage an index variable yourself.

Run:  python 12C_09_enumerate.py

Expected output:
    1. Write code
    2. Test code
    3. Deploy
    Best score at index 1
"""

tasks = ["Write code", "Test code", "Deploy"]
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")

scores = [70, 95, 82]
best_index = max(enumerate(scores), key=lambda pair: pair[1])[0]
print("Best score at index", best_index)
