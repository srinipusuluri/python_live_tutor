r"""Python Zero-to-Practice | A6 Interview Q&A: Complex | Lesson C6: C6. asyncio, threads or processes?

❓ Interview question: When would you use asyncio, threading or
multiprocessing?  ✅ Answer: Use asyncio for large numbers of I/O waits (web
requests, sockets) with one thread and cooperative switching at await. Use
threading for I/O-bound work with blocking libraries. Use multiprocessing for
CPU-bound work, because each process has its own interpreter and GIL. Choose
the simplest tool that fits.

Run:  python A6_C6_asyncio_threads_or_processes.py

Expected output:
    ['response 1', 'response 2', 'response 3']
"""

import asyncio

async def call_api(n):
    await asyncio.sleep(0.01 * (4 - n))      # pretend network wait
    return f"response {n}"

async def main():
    results = await asyncio.gather(*(call_api(n) for n in range(1, 4)))
    print(results)       # results keep the order of the calls

asyncio.run(main())   # the tutor page runs this as: await main()
