# 01 · First steps

Runnable source code for **Item 01 – First steps** of
[Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `01_<lesson>_<name>.py`.

| File | Lesson | Expected output |
|---|---|---|
| `01_01_comments.py` | Comments | `Hello, Python!` |
| `01_02_print_statement.py` | print() statement | `Welcome to Python!` / `15` / `Hello Maya` |
| `01_03_variables.py` | Variables | `Maya` / `16` / `92.5` |
| `01_04_data_types.py` | Data types | `<class 'int'>` ... `<class 'NoneType'>` |
| `01_05_operators.py` | Operators | `Add: 13` ... `Both true? True` |

No extra packages are needed, only Python 3.8 or newer.

---

## 1. Run locally (terminal)

1. Check Python is installed:
   ```bash
   python --version      # or: python3 --version
   ```
   If it is missing, install it from <https://www.python.org/downloads/>.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/01_first_steps
   ```
3. Run one lesson:
   ```bash
   python 01_01_comments.py        # use python3 on macOS/Linux if needed
   ```
4. Run all five in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in 01_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem 01_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (publisher: Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/01_first_steps`.
3. (Optional, recommended) create a virtual environment. Open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   # activate it:
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then press `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
   (Item 01 needs no packages, so there is no `requirements.txt` yet.)
4. Open a lesson file, for example `01_03_variables.py`.
5. Click the **▶ Run Python File** button at the top right, or press `Ctrl+F5` to run without the debugger.
   The output appears in the **Terminal** panel at the bottom.
   You can also run it from the terminal: `python 01_03_variables.py`.

## 3. Run in Google Colab

Colab needs no installation, only a Google account.

**Option A: paste a lesson (quickest)**
1. Go to <https://colab.research.google.com> and click **New notebook**.
2. Open a lesson file on GitHub, copy its code (everything below the `"""` docstring is enough) and paste it into a code cell.
3. Press `Shift+Enter` (or click ▶) to run the cell. The output appears under the cell.

**Option B: clone the repo into Colab**
Put each line in its own cell and run them in order:
```python
!git clone https://github.com/srinipusuluri/python_live_tutor.git
%cd python_live_tutor/01_first_steps
!python 01_01_comments.py
```
Change the file name to run another lesson, or run them all with:
```python
!for f in 01_*.py; do echo "--- $f"; python "$f"; done
```

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run
`!python 01_01_comments.py` in a cell.

> Option B works once this folder has been pushed to the GitHub repo. Until then, use A or C.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | You are in the wrong folder. Run `cd python_live_tutor/01_first_steps` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter (`Ctrl+Shift+P` → *Python: Select Interpreter*). |
| `NameError` in Colab | Run the cells in order from the top. |

## Try it yourself

Change a value (for example `age = 16` to `age = 17`), save, and run the file again to see what changes.
