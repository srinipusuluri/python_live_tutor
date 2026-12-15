r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 07: Event Loops

The asyncio event loop schedules coroutines and runs them whenever they are
ready. create_task starts a coroutine in the background and wait_for adds a
time limit.

Run:  python 12E_07_event_loops.py

Expected output:
    Loop running: True
    background ok
    slow_job timed out
"""

import asyncio

async def slow_job():
    await asyncio.sleep(1)
    return "done"

async def main():
    loop = asyncio.get_running_loop()          # the loop running this code
    print("Loop running:", loop.is_running())

    task = asyncio.create_task(asyncio.sleep(0.05, result="background ok"))
    print(await task)

    try:
        await asyncio.wait_for(slow_job(), timeout=0.1)
    except asyncio.TimeoutError:
        print("slow_job timed out")

asyncio.run(main())   # the tutor page runs this as: await main()
