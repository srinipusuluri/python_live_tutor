# A1 · Python projects

Runnable source code for **Item A1 – Python projects** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A1_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A1_01_qr_code_generator.py` | 01. QR Code Generator | - |
| `A1_02_password_generator.py` | 02. Password Generator | - |
| `A1_03_personal_expense_tracker.py` | 03. Personal Expense Tracker | - |
| `A1_04_text_to_speech_converter.py` | 04. Text-to-Speech Converter | internet |
| `A1_05_weather_information_app.py` | 05. Weather Information App | internet |
| `A1_06_pdf_text_extractor.py` | 06. PDF Text Extractor | sample.pdf file |
| `A1_07_image_processing_tool.py` | 07. Image Processing Tool | - |
| `A1_08_website_data_extractor.py` | 08. Website Data Extractor | internet |
| `A1_09_house_price_predictor.py` | 09. House Price Predictor | - |
| `A1_10_email_spam_classifier.py` | 10. Email Spam Classifier | internet |

Each file's top docstring shows the lesson explanation and the **expected output**.

Packages needed: `beautifulsoup4`, `gTTS`, `matplotlib`, `pandas`, `pillow`, `pypdf`, `qrcode`, `requests`, `scikit-learn` (listed in `requirements.txt`). Everything else is Python's standard library.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A1_python_projects
   ```
3. Install the packages (a virtual environment is recommended, see the VS Code section):
   ```bash
   pip install -r requirements.txt
   ```
4. Run one lesson:
   ```bash
   python A1_01_qr_code_generator.py        # use python3 on macOS/Linux if needed
   ```
5. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A1_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A1_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

**Charts:** lessons using Matplotlib open a chart window. On a server or WSL without a display, run with `MPLBACKEND=Agg python <file>` to skip the window.

**Internet:** lessons marked `internet` download data, models or web pages, so they need a connection (first run of model lessons can take a while).

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A1_python_projects`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Install packages in that terminal: `pip install -r requirements.txt`.
5. Open a lesson file, for example `A1_01_qr_code_generator.py`.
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
%cd python_live_tutor/A1_python_projects
%run A1_01_qr_code_generator.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

Colab already includes beautifulsoup4, gTTS, matplotlib, pandas, pillow, pypdf, qrcode, requests, scikit-learn (the first run of a lesson may take a few seconds to import them). If one is missing, run `!pip install -r requirements.txt`.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A1_python_projects` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |
| `ModuleNotFoundError` | Activate your virtual environment, then `pip install -r requirements.txt`. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
