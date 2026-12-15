# A2 · ML algorithms

Runnable source code for **Item A2 – ML algorithms** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A2_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A2_11_linear_regression.py` | 11. Linear Regression | - |
| `A2_12_logistic_regression.py` | 12. Logistic Regression | - |
| `A2_13_decision_tree.py` | 13. Decision Tree | - |
| `A2_14_random_forest.py` | 14. Random Forest | - |
| `A2_15_k_nearest_neighbors_knn.py` | 15. K-Nearest Neighbors (KNN) | - |
| `A2_16_support_vector_machine_svm.py` | 16. Support Vector Machine (SVM) | internet |
| `A2_17_naive_bayes.py` | 17. Naive Bayes | - |
| `A2_18_k_means_clustering.py` | 18. K-Means Clustering | - |
| `A2_19_rnn_text_classifier.py` | 19. RNN Text Classifier | - |
| `A2_20_cnn_triangles_vs_squares.py` | 20. CNN: Triangles vs Squares | - |

Each file's top docstring shows the lesson explanation and the **expected output**.

Packages needed: `numpy`, `scikit-learn`, `tensorflow` (listed in `requirements.txt`). Everything else is Python's standard library.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A2_ml_algorithms
   ```
3. Install the packages (a virtual environment is recommended, see the VS Code section):
   ```bash
   pip install -r requirements.txt
   ```
4. Run one lesson:
   ```bash
   python A2_11_linear_regression.py        # use python3 on macOS/Linux if needed
   ```
5. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A2_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A2_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

**Internet:** lessons marked `internet` download data, models or web pages, so they need a connection (first run of model lessons can take a while).

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A2_ml_algorithms`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Install packages in that terminal: `pip install -r requirements.txt`.
5. Open a lesson file, for example `A2_11_linear_regression.py`.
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
%cd python_live_tutor/A2_ml_algorithms
%run A2_11_linear_regression.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

Colab already includes numpy, scikit-learn, tensorflow (the first run of a lesson may take a few seconds to import them). If one is missing, run `!pip install -r requirements.txt`.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A2_ml_algorithms` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |
| `ModuleNotFoundError` | Activate your virtual environment, then `pip install -r requirements.txt`. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
