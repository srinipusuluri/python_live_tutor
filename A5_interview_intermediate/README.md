# A5 · Interview Q&A: Intermediate

Runnable source code for **Item A5 – Interview Q&A: Intermediate** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A5_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A5_I1_list_comprehension_vs_generator.py` | I1. List comprehension vs generator | - |
| `A5_I2_what_is_a_decorator.py` | I2. What is a decorator? | - |
| `A5_I3_shallow_vs_deep_copy.py` | I3. Shallow vs deep copy | - |
| `A5_I4_iterable_iterator_generator.py` | I4. Iterable, iterator, generator | - |
| `A5_I5_mutable_default_argument.py` | I5. Mutable default argument | - |
| `A5_I6_args_and_kwargs.py` | I6. *args and **kwargs | - |
| `A5_I7_context_managers.py` | I7. Context managers | - |
| `A5_I8_instance_class_and_static_methods.py` | I8. Instance, class and static methods | - |
| `A5_I9_scope_and_legb.py` | I9. Scope and LEGB | - |
| `A5_I10_sorted_and_key_functions.py` | I10. sorted() and key functions | - |

Each file's top docstring shows the lesson explanation and the **expected output**.

No extra packages are needed, only Python 3.8 or newer.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A5_interview_intermediate
   ```
3. Run one lesson:
   ```bash
   python A5_I1_list_comprehension_vs_generator.py        # use python3 on macOS/Linux if needed
   ```
4. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A5_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A5_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A5_interview_intermediate`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Open a lesson file, for example `A5_I1_list_comprehension_vs_generator.py`.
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
%cd python_live_tutor/A5_interview_intermediate
%run A5_I1_list_comprehension_vs_generator.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A5_interview_intermediate` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
