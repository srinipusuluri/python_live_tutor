r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B8: B8. pathlib and f-strings

✅ Best practice: use pathlib.Path to work with files and folders (it works on
Windows, macOS and Linux) and f-strings to build text.  ❌ Avoid gluing paths
with + and '/' by hand, and avoid old % formatting and long chains of + for
strings.

Run:  python A8_B8_pathlib_and_f_strings.py

Expected output:
    reports/2026/sales_summary.csv
    name: sales_summary.csv
    stem: sales_summary
    suffix: .csv
    parent: reports/2026
    renamed: reports/2026/sales_summary.txt
    exists: True
    Total: 1,234,567.89 | Rate: 7.2% | Name: 'sales_summary'
"""

from pathlib import Path

folder = Path("reports") / "2026"
file_path = folder / "sales_summary.csv"

print(file_path)
print("name:", file_path.name)
print("stem:", file_path.stem)
print("suffix:", file_path.suffix)
print("parent:", file_path.parent)
print("renamed:", file_path.with_suffix(".txt"))

folder.mkdir(parents=True, exist_ok=True)
file_path.write_text("region,total\nNorth,1200\n", encoding="utf-8")
print("exists:", file_path.exists())

total = 1234567.891
rate = 0.0725
print(f"Total: {total:,.2f} | Rate: {rate:.1%} | Name: {file_path.stem!r}")
