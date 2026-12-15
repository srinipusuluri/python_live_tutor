# 12B · Advanced strings & formatting

Runnable source code for **Item 12B – Advanced strings & formatting** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `12B_<lesson>_<name>.py`.

| File | Lesson | Needs input? |
|---|---|---|
| `12B_01_f_strings.py` | F-Strings | no |
| `12B_02_string_formatting.py` | String Formatting | no |
| `12B_03_raw_strings.py` | Raw Strings | no |
| `12B_04_multiline_strings.py` | Multiline Strings | no |
| `12B_05_reverse_and_step_slicing.py` | Reverse & Step Slicing | no |
| `12B_06_regular_expressions.py` | Regular Expressions | no |
| `12B_07_string_interpolation.py` | String Interpolation | no |

Each file's top docstring shows the lesson explanation and the **expected output**.

No extra packages are needed, only Python 3.8 or newer.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/12B_advanced_strings_and_formatting
   ```
3. Run one lesson:
   ```bash
   python 12B_01_f_strings.py        # use python3 on macOS/Linux if needed
   ```
4. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in 12B_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem 12B_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/12B_advanced_strings_and_formatting`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Open a lesson file, for example `12B_01_f_strings.py`.
5. Click **▶ Run Python File** (top right) or press `Ctrl+F5`. Output appears in the **Terminal** panel.

## 3. Run in Google Colab

Colab needs no installation, only a Google account.

**Option A: paste a lesson (quickest)**
1. Go to <https://colab.research.google.com> and click **New notebook**.
2. Open a lesson file on GitHub, copy the code (below the `"""` docstring is enough) and paste it into a code cell.
3. Press `Shift+Enter`. Output appears under the cell.

**Option B: clone the repo into Colab** (one line per cell, run in order)
```python
!git clone https://github.com/srinipusuluri/python_live_tutor.git
%cd python_live_tutor/12B_advanced_strings_and_formatting
%run 12B_01_f_strings.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/12B_advanced_strings_and_formatting` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
