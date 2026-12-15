r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R8: R8. Build a rate limiter

❓ Interview question: Design a simple rate limiter that allows at most N calls
per time window.  ✅ Answer: Keep the timestamps of recent calls in a deque. On
each request remove timestamps older than the window; if fewer than N remain,
allow the call and record it, otherwise reject. Injecting the clock makes it
easy to test.

Run:  python A7_R8_build_a_rate_limiter.py

Expected output:
    t= 0 allowed=True
    t= 1 allowed=True
    t= 2 allowed=False
    t=10 allowed=True
    t=11 allowed=True
"""

from collections import deque

class RateLimiter:
    def __init__(self, max_calls, period, clock):
        self.max_calls, self.period, self.clock = max_calls, period, clock
        self.calls = deque()

    def allow(self):
        now = self.clock()
        while self.calls and now - self.calls[0] >= self.period:
            self.calls.popleft()               # forget calls outside the window
        if len(self.calls) < self.max_calls:
            self.calls.append(now)
            return True
        return False

fake_time = [0]
limiter = RateLimiter(max_calls=2, period=10, clock=lambda: fake_time[0])

for t in [0, 1, 2, 10, 11]:
    fake_time[0] = t
    print(f"t={t:>2} allowed={limiter.allow()}")
