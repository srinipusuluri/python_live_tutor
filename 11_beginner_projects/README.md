# 11 · Beginner projects

Runnable source code for **Item 11 – Beginner projects** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `11_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `11_01_password_generator.py` | Password Generator | input |
| `11_02_number_guessing_game.py` | Number Guessing Game | input |
| `11_03_dice_roller.py` | Dice Roller | input |
| `11_04_rock_paper_scissors.py` | Rock Paper Scissors | input |
| `11_05_simple_calculator.py` | Simple Calculator | input |
| `11_06_countdown_timer.py` | Countdown Timer | input |
| `11_07_unit_converter.py` | Unit Converter | input |

Each file's top docstring shows the lesson explanation and the **expected output**.

No extra packages are needed, only Python 3.8 or newer.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/11_beginner_projects
   ```
3. Run one lesson:
   ```bash
   python 11_01_password_generator.py        # use python3 on macOS/Linux if needed
   ```
4. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in 11_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem 11_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

**Lessons that ask for input:** the program waits for you to type in the terminal. Example inputs to try:

| File | Type these (one per prompt) |
|---|---|
| `11_01_password_generator.py` | 12 |
| `11_02_number_guessing_game.py` | 10 ⏎ 15 ⏎ 18 |
| `11_03_dice_roller.py` | 3 |
| `11_04_rock_paper_scissors.py` | rock |
| `11_05_simple_calculator.py` | 12 ⏎ * ⏎ 3 |
| `11_06_countdown_timer.py` | 3 |
| `11_07_unit_converter.py` | 5 ⏎ km |

(The guessing game picks a random number from 1 to 20, so keep guessing until it says Correct.)

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/11_beginner_projects`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Open a lesson file, for example `11_01_password_generator.py`.
5. Click **▶ Run Python File** (top right) or press `Ctrl+F5`. Output appears in the **Terminal** panel. For lessons that ask for input, click in the terminal and type your answers.

## 3. Run in Google Colab

Colab needs no installation, only a Google account.

**Option A: paste a lesson (quickest)**
1. Go to <https://colab.research.google.com> and click **New notebook**.
2. Open a lesson file on GitHub, copy the code (below the `"""` docstring is enough) and paste it into a code cell.
3. Press `Shift+Enter`. Output appears under the cell. Lessons with `input()` show a text box under the cell where you type your answer.

**Option B: clone the repo into Colab** (one line per cell, run in order)
```python
!git clone https://github.com/srinipusuluri/python_live_tutor.git
%cd python_live_tutor/11_beginner_projects
%run 11_01_password_generator.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/11_beginner_projects` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
