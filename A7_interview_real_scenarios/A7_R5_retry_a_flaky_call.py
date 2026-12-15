r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R5: R5. Retry a flaky call

❓ Interview question: A network call fails sometimes. How do you retry it with
exponential backoff?  ✅ Answer: Wrap the call in a decorator that catches only
the errors worth retrying, waits longer after each failure (delay, 2 x delay,
4 x delay...), and re-raises after the last attempt. Add a little random
jitter in production and always set a maximum number of attempts.

Run:  python A7_R5_retry_a_flaky_call.py

Expected output:
    Attempt 1 failed: server busy
    Attempt 2 failed: server busy
    OK
"""

import time
from functools import wraps

def retry(times=3, delay=0.01):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as err:
                    print(f"Attempt {attempt} failed: {err}")
                    if attempt == times:
                        raise
                    time.sleep(delay * 2 ** (attempt - 1))   # exponential backoff
        return wrapper
    return decorator

state = {"calls": 0}

@retry(times=3)
def flaky():
    state["calls"] += 1
    if state["calls"] < 3:
        raise ConnectionError("server busy")
    return "OK"

print(flaky())
