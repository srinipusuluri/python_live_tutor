r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R4: R4. Safely parse an API response

❓ Interview question: An API returns JSON where some fields may be missing.
How do you read it safely?  ✅ Answer: Parse with json.loads, then use
dict.get() with defaults for optional keys, and guard lists before indexing.
Wrap parsing in try/except json.JSONDecodeError to handle invalid input.
Validate the structure early so errors are clear.

Run:  python A7_R4_safely_parse_an_api_response.py

Expected output:
    Dallas n/a
    None
    Invalid JSON: Expecting property name enclosed in double quotes
"""

import json

raw = '{"user": {"name": "Ana", "address": {"city": "Dallas"}}, "orders": []}'
data = json.loads(raw)

address = data.get("user", {}).get("address", {})
print(address.get("city", "unknown"), address.get("zip", "n/a"))

orders = data.get("orders")
print(orders[0] if orders else None)        # guard before indexing

try:
    json.loads("{bad json}")
except json.JSONDecodeError as err:
    print("Invalid JSON:", err.msg)
