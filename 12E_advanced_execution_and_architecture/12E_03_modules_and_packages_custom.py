r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 03: Modules and Packages (custom)

A module is a .py file; a package is a folder with modules (and usually
__init__.py). This example creates a tiny package on the fly, then imports
from it.

Run:  python 12E_03_modules_and_packages_custom.py

Expected output:
    108.0
    shop.prices
"""

import sys, os, tempfile, importlib

folder = tempfile.mkdtemp()
pkg = os.path.join(folder, "shop")
os.makedirs(pkg)
open(os.path.join(pkg, "__init__.py"), "w").close()      # marks a package
with open(os.path.join(pkg, "prices.py"), "w") as f:
    f.write("def with_tax(price, rate=0.08):\n    return round(price * (1 + rate), 2)\n")

sys.path.insert(0, folder)            # let Python find the new package
importlib.invalidate_caches()

from shop.prices import with_tax
print(with_tax(100))
print(with_tax.__module__)
