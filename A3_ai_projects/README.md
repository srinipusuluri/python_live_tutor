# A3 · AI projects

Runnable source code for **Item A3 – AI projects** of [Python Zero-to-Practice](https://srinipusuluri.github.io/python_live_tutor/).
Each lesson in the tutor is one `.py` file here, numbered `A3_<lesson>_<name>.py`.

| File | Lesson | Needs |
|---|---|---|
| `A3_21_ai_sentiment_analyzer.py` | 21. AI Sentiment Analyzer | internet |
| `A3_22_image_classification.py` | 22. Image Classification | internet |
| `A3_23_handwritten_digit_recognition.py` | 23. Handwritten Digit Recognition | internet |
| `A3_24_resume_analyzer.py` | 24. Resume Analyzer | internet |
| `A3_25_ai_document_summarizer.py` | 25. AI Document Summarizer | internet |
| `A3_26_ai_chatbot.py` | 26. AI Chatbot | input, API key |
| `A3_27_langchain_question_answering_app.py` | 27. LangChain Question-Answering App | API key |
| `A3_28_rag_document_question_answering.py` | 28. RAG Document Question-Answering | API key |
| `A3_29_pdf_ai_chatbot.py` | 29. PDF AI Chatbot | API key, Streamlit app |
| `A3_30_simple_ai_agent.py` | 30. Simple AI Agent | API key |

Each file's top docstring shows the lesson explanation and the **expected output**.

Packages needed: `faiss-cpu`, `langchain`, `langchain-community`, `langchain-openai`, `langchain-text-splitters`, `numpy`, `openai`, `pillow`, `pypdf`, `scikit-learn`, `spacy`, `streamlit`, `tensorflow`, `torch`, `transformers` (listed in `requirements.txt`). Everything else is Python's standard library.

---

## 1. Run locally (terminal)

1. Check Python: `python --version` (or `python3 --version`). Install from <https://www.python.org/downloads/> if missing.
2. Get the code:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor.git
   cd python_live_tutor/A3_ai_projects
   ```
3. Install the packages (a virtual environment is recommended, see the VS Code section):
   ```bash
   pip install -r requirements.txt
   ```
4. Run one lesson:
   ```bash
   python A3_21_ai_sentiment_analyzer.py        # use python3 on macOS/Linux if needed
   ```
5. Run all of them in order:
   ```bash
   # macOS / Linux / Git Bash
   for f in A3_*.py; do echo "--- $f"; python3 "$f"; done
   ```
   ```powershell
   # Windows PowerShell
   Get-ChildItem A3_*.py | ForEach-Object { "--- $($_.Name)"; python $_.Name }
   ```

**Lessons that ask for input:** the program waits for you to type in the terminal. Example inputs to try:

| File | Type these (one per prompt) |
|---|---|
| `A3_26_ai_chatbot.py` | What is a list? ⏎ quit |

(The guessing game picks a random number from 1 to 20, so keep guessing until it says Correct.)

**API key:** lessons marked `API key` call the OpenAI API and need your own key (it may cost a little). Never paste a key into code you commit.
```bash
export OPENAI_API_KEY="sk-..."          # macOS / Linux
$env:OPENAI_API_KEY="sk-..."            # Windows PowerShell
```
In VS Code set it in the same terminal before running. In Colab use the 🔑 **Secrets** panel, then `import os; os.environ["OPENAI_API_KEY"] = userdata.get("OPENAI_API_KEY")` (with `from google.colab import userdata`).

**Streamlit apps:** run these with `streamlit run <file>.py` (not `python`). A browser tab opens at <http://localhost:8501>. They are easiest locally or in VS Code; Colab cannot open the app window directly.

**Internet:** lessons marked `internet` download data, models or web pages, so they need a connection (first run of model lessons can take a while).

## 2. Run in VS Code

1. Install [VS Code](https://code.visualstudio.com/) and the **Python** extension (Microsoft) from the Extensions panel (`Ctrl+Shift+X`).
2. **File → Open Folder…** and choose `python_live_tutor/A3_ai_projects`.
3. Create a virtual environment: open a terminal with ``Ctrl+` `` and run:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```
   Then `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `.venv` one.
4. Install packages in that terminal: `pip install -r requirements.txt`.
5. Open a lesson file, for example `A3_21_ai_sentiment_analyzer.py`.
6. Click **▶ Run Python File** (top right) or press `Ctrl+F5`. Output appears in the **Terminal** panel. For lessons that ask for input, click in the terminal and type your answers.

## 3. Run in Google Colab

Colab needs no installation, only a Google account.

**Option A: paste a lesson (quickest)**
1. Go to <https://colab.research.google.com> and click **New notebook**.
2. Open a lesson file on GitHub, copy the code (below the `"""` docstring is enough) and paste it into a code cell.
3. Press `Shift+Enter`. Output appears under the cell. Lessons with `input()` show a text box under the cell where you type your answer.

**Option B: clone the repo into Colab** (one line per cell, run in order)
```python
!git clone https://github.com/srinipusuluri/python_live_tutor.git
%cd python_live_tutor/A3_ai_projects
%run A3_21_ai_sentiment_analyzer.py
```
Change the file name to run another lesson. `%run` also works for lessons that ask for input.

Colab already includes faiss-cpu, langchain, langchain-community, langchain-openai, langchain-text-splitters, numpy, openai, pillow, pypdf, scikit-learn, spacy, streamlit, tensorflow, torch, transformers (the first run of a lesson may take a few seconds to import them). If one is missing, run `!pip install -r requirements.txt`.

**Option C: upload the files**
Click the 📁 **Files** icon in Colab's left sidebar, drag in the `.py` files, then run `%run <file>.py` in a cell.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3`, or reinstall Python and tick **Add Python to PATH** (Windows). |
| `can't open file ... No such file or directory` | Wrong folder. Run `cd python_live_tutor/A3_ai_projects` first. |
| VS Code has no ▶ button | Install the Python extension and select an interpreter. |
| `ModuleNotFoundError` | Activate your virtual environment, then `pip install -r requirements.txt`. |

## Try it yourself

Change a value, save, and run the file again to see what changes.
