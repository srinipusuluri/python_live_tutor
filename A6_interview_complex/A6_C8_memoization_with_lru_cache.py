r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C8: C8. Memoization with lru_cache

❓ Interview question: How can you speed up a recursive function like
Fibonacci?  ✅ Answer: Use memoization: store results of earlier calls so each
input is calculated only once. functools.lru_cache does it with one decorator
and turns the exponential-time recursive Fibonacci into linear time. The
cached arguments must be hashable.

Run:  python A6_C8_memoization_with_lru_cache.py

Expected output:
    12586269025
    CacheInfo(hits=48, misses=51, maxsize=None, currsize=51)
"""

from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(50))
print(fib.cache_info())
