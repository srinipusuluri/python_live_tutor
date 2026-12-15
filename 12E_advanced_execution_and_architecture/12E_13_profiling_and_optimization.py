r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 13: Profiling and Optimization

Measure before you optimise. timeit times small snippets and cProfile shows
which functions use the most time.

Run:  python 12E_13_profiling_and_optimization.py

Expected output:
    Example (times vary on your computer):
    loop: 0.085s  comprehension: 0.052s
    fib calls: 1973
"""

import timeit, cProfile, pstats

loop_t = timeit.timeit("r = []\nfor x in range(1000): r.append(x * 2)", number=2000)
comp_t = timeit.timeit("[x * 2 for x in range(1000)]", number=2000)
print(f"loop: {loop_t:.3f}s  comprehension: {comp_t:.3f}s")

def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

profiler = cProfile.Profile()
profiler.enable()
fib(15)
profiler.disable()
stats = pstats.Stats(profiler)
print("fib calls:", stats.stats[next(k for k in stats.stats if k[2] == "fib")][1])
