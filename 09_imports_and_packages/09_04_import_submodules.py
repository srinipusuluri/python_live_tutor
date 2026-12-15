r"""Python Zero-to-Practice | 09 Imports & packages | Lesson 04: Import submodules

Packages organize related modules into a directory hierarchy. You can import a
submodule, for example from pathlib import Path or import
xml.etree.ElementTree.

Run:  python 09_04_import_submodules.py

Expected output:
    2026
    .txt
"""

from datetime import date  # Import selected names from this module
from pathlib import Path  # Import selected names from this module
print(date(2026, 12, 9).year)  # Display this value in the output
print(Path("notes.txt").suffix)  # Display this value in the output
