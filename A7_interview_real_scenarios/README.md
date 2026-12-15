# A7 · Interview Q&A: Real scenarios

Runnable source code for **Item A7 – Interview Q&A: Real scenarios** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A7_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A7_R1_process_a_huge_log_file.py` | R1. Process a huge log file | - |
| `A7_R2_remove_duplicates.py` | R2. Remove duplicates | - |
| `A7_R3_most_common_words.py` | R3. Most common words | - |
| `A7_R4_safely_parse_an_api_response.py` | R4. Safely parse an API response | - |
| `A7_R5_retry_a_flaky_call.py` | R5. Retry a flaky call | - |
| `A7_R6_clean_messy_data.py` | R6. Clean messy data | - |
| `A7_R7_validate_user_input.py` | R7. Validate user input | - |
| `A7_R8_build_a_rate_limiter.py` | R8. Build a rate limiter | - |
| `A7_R9_logging_in_production.py` | R9. Logging in production | - |
| `A7_R10_test_your_code.py` | R10. Test your code | - |

Each file's top docstring shows the lesson explanation and the **expected output**.

Packages needed: `pandas` (listed in `requirements.txt`). Everything else is Python's standard library.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A7_interview_real_scenarios
   ```
3. Install the packages (a virtual environment is recommended, see the VS Code section):
   ```bash
   pip install -r requirements.txt
   ```
4. Run one lesson:
   ```bash
   python A7_R1_process_a_huge_log_file.py        # use python3 on macOS/Linux if needed
   ```
5. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A7_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A7_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A7_interview_real_scenarios`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Install packages in that terminal: `pip install -r requirements.txt`.
5. Open a lesson file, for example `A7_R1_process_a_huge_log_file.py`.
6. Click **▶ Run Python File** (top right) or press `Ctrl+F5`. Output appears in the **Terminal** panel.

## 3. Run in Google Colab

Colab needs no installation, only a Google account.

**Option A: paste a lesson (quickest)**
1. Go to <https://colab.research.google.com> and click **New notebook**.
2. Open a lesson file on GitHub, copy the code (below the `"""` docstring is enough) and paste it into a code cell.
3. Press `Shift+Enter`. Output appears under the cell.

**Option B: clone the repo into Colab** (one line per cell, run in order)
```python
!git clone https://github.com/srinipusuluri/python_live_tutor.git
%cd python_live_tutor/A7_interview_real_scenarios
%run A7_R1_process_a_huge_log_file.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

Colab already includes pandas (the first run of a lesson may take a few seconds to import them). If one is missing, run `!pip install -r requirements.txt`.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A7_interview_real_scenarios` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |
| `ModuleNotFoundError` | Activate your virtual environment, then `pip install -r requirements.txt`. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
