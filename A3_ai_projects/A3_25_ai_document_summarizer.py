r"""Python Zero-to-Practice | A3 AI projects | Lesson 25: 25. AI Document Summarizer

Summarize long text documents into a short, readable summary. Long text is
split into chunks the model can handle, then each chunk is summarized.

Run:  python A3_25_ai_document_summarizer.py

Expected output:
    Example output:
    Python is a popular language for beginners and experts. It is used in web development, data science and AI.
"""

# pip install transformers torch
# transformers provides a ready-trained summarizing model
from transformers import pipeline

# Load the model
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

# Long text is too big for the model, so split it into pieces
def chunk_words(text, size=400):
    words = text.split()
    for start in range(0, len(words), size):
        # yield hands back one piece at a time
        yield " ".join(words[start:start + size])

# Read the article from a file
with open("article.txt", encoding="utf-8") as file:
    text = file.read()

# Summarize each piece and keep the results
parts = []
for chunk in chunk_words(text):
    summary = summarizer(chunk, max_length=80, min_length=25, do_sample=False)
    parts.append(summary[0]["summary_text"])

# Join the small summaries together
print("\n".join(parts))
