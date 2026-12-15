r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R1: R1. Process a huge log file

❓ Interview question: You must count errors in a 20 GB log file. How do you do
it without running out of memory?  ✅ Answer: Never read the whole file with
read() or readlines(). Iterate over the file object, which reads one line at a
time, and use a generator to filter. Memory use stays small no matter how big
the file is.

Run:  python A7_R1_process_a_huge_log_file.py

Expected output:
    2
    ['ERROR db down', 'ERROR timeout']
"""

import os
import tempfile

path = os.path.join(tempfile.mkdtemp(), "app.log")
with open(path, "w") as f:
    f.write("INFO start\nERROR db down\nINFO ok\nERROR timeout\n")

def error_lines(file_path):
    with open(file_path) as file:
        for line in file:                    # one line at a time
            if line.startswith("ERROR"):
                yield line.strip()

errors = list(error_lines(path))
print(len(errors))
print(errors)
