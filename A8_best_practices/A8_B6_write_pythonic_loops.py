r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B6: B6. Write Pythonic loops

✅ Best practice: use enumerate() when you need an index, zip() to walk two
lists together, comprehensions for simple transformations, and generators for
large data.  ❌ Avoid range(len(items)) and manual counters when a built-in
does the job.

Run:  python A8_B6_write_pythonic_loops.py

Expected output:
    1 Asha
    2 Ben
    3 Chen
    Asha: 88
    Ben: 92
    Chen: 79
    Passed: ['Asha', 'Ben']
    {'Asha': 88, 'Ben': 92, 'Chen': 79}
    Sum of squares: 22449
"""

names = ["Asha", "Ben", "Chen"]
scores = [88, 92, 79]

for position, name in enumerate(names, start=1):      # index without range(len())
    print(position, name)

for name, score in zip(names, scores):                # walk lists together
    print(f"{name}: {score}")

passed = [name for name, score in zip(names, scores) if score >= 80]
print("Passed:", passed)

lookup = {name: score for name, score in zip(names, scores)}
print(lookup)

total_squares = sum(score ** 2 for score in scores)   # generator: no temporary list
print("Sum of squares:", total_squares)
