r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 05: Multiprocessing

multiprocessing runs work in separate processes, so CPU-heavy code can use
several cores at once. A Pool maps a function over many inputs.

Run:  python 12E_05_multiprocessing.py

Expected output:
    [1, 4, 9, 16, 25]
"""

def square(n):
    return n * n

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    try:
        from multiprocessing import Pool
        with Pool(processes=2) as pool:
            results = pool.map(square, numbers)
    except Exception:                  # browsers cannot start processes
        results = list(map(square, numbers))
    print(results)
