r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R10: R10. Test your code

❓ Interview question: How do you test a function? Show a simple unit test.  ✅
Answer: Write small automated tests with unittest (built in) or pytest. Test
normal cases, edge cases and expected errors, and run them on every change.
Tests document behavior and catch regressions early.

Run:  python A7_R10_test_your_code.py

Expected output:
    Tests run: 3 | Failures: 0 | All passed: True
"""

import io
import unittest

def apply_discount(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError("percent must be 0-100")
    return round(price * (1 - percent / 100), 2)

class TestDiscount(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(apply_discount(100, 15), 85.0)
    def test_zero_percent(self):
        self.assertEqual(apply_discount(50, 0), 50)
    def test_invalid_percent(self):
        with self.assertRaises(ValueError):
            apply_discount(10, 120)

suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestDiscount)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print("Tests run:", result.testsRun, "| Failures:", len(result.failures), "| All passed:", result.wasSuccessful())
