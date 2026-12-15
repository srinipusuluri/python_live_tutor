# A4 · Interview Q&A: Basics

Runnable source code for **Item A4 – Interview Q&A: Basics** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A4_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A4_B1_interpreted_or_compiled.py` | B1. Interpreted or compiled? | - |
| `A4_B2_list_vs_tuple.py` | B2. List vs tuple | - |
| `A4_B3_mutable_vs_immutable.py` | B3. Mutable vs immutable | - |
| `A4_B4_vs_is.py` | B4. == vs is | - |
| `A4_B5_missing_dictionary_keys.py` | B5. Missing dictionary keys | - |
| `A4_B6_break_continue_pass.py` | B6. break, continue, pass | - |
| `A4_B7_truthy_and_falsy_values.py` | B7. Truthy and falsy values | - |
| `A4_B8_are_strings_mutable.py` | B8. Are strings mutable? | - |
| `A4_B9_what_does_range_return.py` | B9. What does range() return? | - |
| `A4_B10_try_except_else_finally.py` | B10. try / except / else / finally | - |

Each file's top docstring shows the lesson explanation and the **expected output**.

No extra packages are needed, only Python 3.8 or newer.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A4_interview_basics
   ```
3. Run one lesson:
   ```bash
   python A4_B1_interpreted_or_compiled.py        # use python3 on macOS/Linux if needed
   ```
4. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A4_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A4_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A4_interview_basics`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Open a lesson file, for example `A4_B1_interpreted_or_compiled.py`.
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
%cd python_live_tutor/A4_interview_basics
%run A4_B1_interpreted_or_compiled.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A4_interview_basics` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
