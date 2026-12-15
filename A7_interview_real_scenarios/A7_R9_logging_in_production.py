r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R9: R9. Logging in production

❓ Interview question: Why use the logging module instead of print() in
production?  ✅ Answer: logging gives severity levels (DEBUG, INFO, WARNING,
ERROR), timestamps, formatting, multiple destinations (console, files,
services) and can be switched on or off without changing code. print() has
none of that and is hard to filter or route.

Run:  python A7_R9_logging_in_production.py

Expected output:
    INFO | Processing order 101
    INFO | Processing order 102
    ERROR | Invalid quantity 0 for order 102
"""

import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO,
                    format="%(levelname)s | %(message)s", force=True)
log = logging.getLogger("orders")

def process(order_id, quantity):
    log.info("Processing order %s", order_id)
    if quantity <= 0:
        log.error("Invalid quantity %s for order %s", quantity, order_id)
        return False
    log.debug("this DEBUG line is hidden at INFO level")
    return True

process(101, 2)
process(102, 0)
