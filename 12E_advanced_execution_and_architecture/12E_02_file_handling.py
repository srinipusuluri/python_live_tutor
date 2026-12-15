r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 02: File Handling

Python can read and write text, JSON, CSV and binary files. Use with open(...)
so files close automatically, and the json and csv modules for structured
data.

Run:  python 12E_02_file_handling.py

Expected output:
    {'theme': 'dark', 'retries': 3}
    ['Ana', 'Bo']
    b'Hi!'
"""

import json, csv, os, tempfile

folder = tempfile.mkdtemp()

# JSON
json_path = os.path.join(folder, "config.json")
with open(json_path, "w") as f:
    json.dump({"theme": "dark", "retries": 3}, f)
with open(json_path) as f:
    print(json.load(f))

# CSV
csv_path = os.path.join(folder, "scores.csv")
with open(csv_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows([{"name": "Ana", "score": 91}, {"name": "Bo", "score": 78}])
with open(csv_path, newline="") as f:
    print([row["name"] for row in csv.DictReader(f)])

# Binary
bin_path = os.path.join(folder, "data.bin")
with open(bin_path, "wb") as f:
    f.write(bytes([72, 105, 33]))
with open(bin_path, "rb") as f:
    print(f.read())
