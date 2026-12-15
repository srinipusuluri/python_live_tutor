# A8 · Python Best Practices

Runnable source code for **Item A8 – Python Best Practices** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A8_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A8_B1_naming_and_pep_8_style.py` | B1. Naming and PEP 8 style | - |
| `A8_B2_type_hints_and_docstrings.py` | B2. Type hints and docstrings | - |
| `A8_B3_use_with_for_files_and_resources.py` | B3. Use with for files and resources | - |
| `A8_B4_catch_specific_exceptions.py` | B4. Catch specific exceptions | - |
| `A8_B5_avoid_mutable_default_arguments.py` | B5. Avoid mutable default arguments | - |
| `A8_B6_write_pythonic_loops.py` | B6. Write Pythonic loops | - |
| `A8_B7_use_dataclasses_for_data_containers.py` | B7. Use dataclasses for data containers | - |
| `A8_B8_pathlib_and_f_strings.py` | B8. pathlib and f-strings | - |
| `A8_B9_choose_the_right_data_structure.py` | B9. Choose the right data structure | - |
| `A8_B10_config_secrets_and_the_main_guard.py` | B10. Config, secrets and the main guard | API key |

Each file's top docstring shows the lesson explanation and the **expected output**.

No extra packages are needed, only Python 3.8 or newer.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A8_best_practices
   ```
3. Run one lesson:
   ```bash
   python A8_B1_naming_and_pep_8_style.py        # use python3 on macOS/Linux if needed
   ```
4. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A8_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A8_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

**API key:** lessons marked `API key` call the OpenAI API and need your own key (it may cost a little). Never paste a key into code you commit.
```bash
export OPENAI_API_KEY="sk-..."          # macOS / Linux
$env:OPENAI_API_KEY="sk-..."            # Windows PowerShell
```
In VS Code set it in the same terminal before running. In Colab use the 🔑 **Secrets** panel, then `import os; os.environ["OPENAI_API_KEY"] = userdata.get("OPENAI_API_KEY")` (with `from google.colab import userdata`).

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A8_best_practices`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Open a lesson file, for example `A8_B1_naming_and_pep_8_style.py`.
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
%cd python_live_tutor/A8_best_practices
%run A8_B1_naming_and_pep_8_style.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A8_best_practices` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
