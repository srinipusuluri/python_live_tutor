r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C1: C1. The GIL

❓ Interview question: What is the GIL and how does it affect threads?  ✅
Answer: The Global Interpreter Lock lets only one thread run Python bytecode
at a time in CPython. Threads still help for I/O-bound work (waiting on
networks or disks) because the lock is released while waiting, but they do not
speed up CPU-bound work. For CPU-heavy tasks use multiprocessing or native
libraries such as NumPy; for many connections use asyncio.

Run:  python A6_C1_the_gil.py

Expected output:
                  io -> threads or asyncio
                 cpu -> multiprocessing
    many-connections -> asyncio
    [2, 4, 6]
"""

from concurrent.futures import ThreadPoolExecutor

def choose(task):
    return {
        "io": "threads or asyncio",
        "cpu": "multiprocessing",
        "many-connections": "asyncio",
    }[task]

for task in ("io", "cpu", "many-connections"):
    print(f"{task:>16} -> {choose(task)}")

def fake_io(n):
    return n * 2

try:
    with ThreadPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(fake_io, [1, 2, 3])))
except RuntimeError:                      # browsers cannot start threads
    print([fake_io(n) for n in [1, 2, 3]])
