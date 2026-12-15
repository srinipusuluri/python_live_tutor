r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 06: Asynchronous Programming

async def defines a coroutine and await pauses it until another coroutine
finishes. While one task waits, others can run, which is great for many
network calls.

Run:  python 12E_06_asynchronous_programming.py

Expected output:
    ['A finished', 'B finished', 'C finished']
"""

import asyncio

async def fetch(name, seconds):
    await asyncio.sleep(seconds)           # waiting does not block others
    return f"{name} finished"

async def main():
    results = await asyncio.gather(        # run together
        fetch("A", 0.2), fetch("B", 0.1), fetch("C", 0.05)
    )
    print(results)

asyncio.run(main())   # the tutor page runs this as: await main()
