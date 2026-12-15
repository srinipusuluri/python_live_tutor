r"""Python Zero-to-Practice | 10 Python libraries | Lesson 01: NumPy

NumPy is a foundational library for numerical computing. Its ndarray stores
multi-dimensional arrays and supports fast vectorized operations. This example
shows ten commonly used functions.

Run:  python 10_01_numpy.py

Expected output:
    [10 20 30 40]
    [0 2 4 6 8]
    [0. 0. 0.]
    [0.   0.25 0.5  0.75 1.  ]
    [[10 20]
     [30 40]]
    Sum: 100
    Mean: 25.0
    Max: 40
    Where > 15: (array([1, 2, 3]),)
    [10 20 30 40 50]
"""

import numpy as np

a = np.array([10, 20, 30, 40])             # 1. array(): make an array
print(a)
print(np.arange(0, 10, 2))                 # 2. arange(): numbers in steps
print(np.zeros(3))                         # 3. zeros(): array of zeros
print(np.linspace(0, 1, 5))                # 4. linspace(): evenly spaced values
print(a.reshape(2, 2))                     # 5. reshape(): change the shape
print("Sum:", np.sum(a))                   # 6. sum(): add everything
print("Mean:", np.mean(a))                 # 7. mean(): average
print("Max:", np.max(a))                   # 8. max(): largest value
print("Where > 15:", np.where(a > 15))     # 9. where(): positions that match
print(np.concatenate([a, np.array([50])])) # 10. concatenate(): join arrays
