# A6 · Interview Q&A: Complex

Runnable source code for **Item A6 – Interview Q&A: Complex** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A6_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A6_C1_the_gil.py` | C1. The GIL | - |
| `A6_C2_method_resolution_order.py` | C2. Method Resolution Order | - |
| `A6_C3_metaclasses.py` | C3. Metaclasses | - |
| `A6_C4_descriptors_and_property.py` | C4. Descriptors and @property | - |
| `A6_C5_garbage_collection.py` | C5. Garbage collection | - |
| `A6_C6_asyncio_threads_or_processes.py` | C6. asyncio, threads or processes? | - |
| `A6_C7_late_binding_in_closures.py` | C7. Late binding in closures | - |
| `A6_C8_memoization_with_lru_cache.py` | C8. Memoization with lru_cache | - |
| `A6_C9_implement_an_lru_cache.py` | C9. Implement an LRU cache | - |
| `A6_C10_eq_and_hash.py` | C10. __eq__ and __hash__ | - |

Each file's top docstring shows the lesson explanation and the **expected output**.

No extra packages are needed, only Python 3.8 or newer.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A6_interview_complex
   ```
3. Run one lesson:
   ```bash
   python A6_C1_the_gil.py        # use python3 on macOS/Linux if needed
   ```
4. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A6_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A6_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A6_interview_complex`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Open a lesson file, for example `A6_C1_the_gil.py`.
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
%cd python_live_tutor/A6_interview_complex
%run A6_C1_the_gil.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A6_interview_complex` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
