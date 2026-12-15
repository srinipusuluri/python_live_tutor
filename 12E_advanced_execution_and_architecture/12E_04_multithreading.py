r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 04: Multithreading

Threads let several tasks make progress at once, which is ideal for waiting on
I/O such as downloads. Use a Lock to protect shared data.

Run:  python 12E_04_multithreading.py

Expected output:
    ['page 1 done', 'page 2 done', 'page 3 done']
    [1, 2, 3]
"""

from concurrent.futures import ThreadPoolExecutor
import threading

lock = threading.Lock()
downloaded = []

def fetch(page):                       # pretend this waits on the network
    with lock:                         # protect the shared list
        downloaded.append(page)
    return f"page {page} done"

try:
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(fetch, [1, 2, 3]))
except RuntimeError:                   # browsers cannot start threads
    results = [fetch(p) for p in [1, 2, 3]]

print(results)
print(sorted(downloaded))
