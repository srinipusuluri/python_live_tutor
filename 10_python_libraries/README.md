# 10 · Python libraries

Runnable source code for **Item 10 – Python libraries** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `10_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `10_01_numpy.py` | NumPy | - |
| `10_02_pandas.py` | Pandas | - |
| `10_03_matplotlib.py` | Matplotlib | - |
| `10_04_scikit_learn.py` | Scikit-learn | internet |
| `10_05_tensorflow.py` | TensorFlow | - |
| `10_06_pytorch.py` | PyTorch | - |

Each file's top docstring shows the lesson explanation and the **expected output**.

Packages needed: `matplotlib`, `numpy`, `pandas`, `scikit-learn`, `tensorflow`, `torch` (listed in `requirements.txt`). Everything else is Python's standard library.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/10_python_libraries
   ```
3. Install the packages (a virtual environment is recommended, see the VS Code section):
   ```bash
   pip install -r requirements.txt
   ```
4. Run one lesson:
   ```bash
   python 10_01_numpy.py        # use python3 on macOS/Linux if needed
   ```
5. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in 10_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem 10_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

**Charts:** lessons using Matplotlib open a chart window. On a server or WSL without a display, run with `MPLBACKEND=Agg python <file>` to skip the window.

**Internet:** lessons marked `internet` download data, models or web pages, so they need a connection (first run of model lessons can take a while).

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/10_python_libraries`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Install packages in that terminal: `pip install -r requirements.txt`.
5. Open a lesson file, for example `10_01_numpy.py`.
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
%cd python_live_tutor/10_python_libraries
%run 10_01_numpy.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

Colab already includes matplotlib, numpy, pandas, scikit-learn, tensorflow, torch (the first run of a lesson may take a few seconds to import them). If one is missing, run `!pip install -r requirements.txt`.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/10_python_libraries` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |
| `ModuleNotFoundError` | Activate your virtual environment, then `pip install -r requirements.txt`. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
