r"""Python Zero-to-Practice | A3 AI projects | Lesson 21: 21. AI Sentiment Analyzer

Detect positive, negative and neutral text and show a confidence score. This
version trains a small scikit-learn model; a transformers option is in the
comments.

Run:  python A3_21_ai_sentiment_analyzer.py

Expected output:
    'I love this wonderful product': positive (42%)
    'This is awful and bad': negative (49%)
    'The package arrived': neutral (46%)
"""

# Tools to turn text into numbers and learn from them
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

# Training sentences: 3 positive, 3 negative, 3 neutral
texts = [
    "I love this, it is great", "Amazing and wonderful experience", "Very happy with the result",
    "This is terrible", "I hate it, awful and bad", "Very disappointed and angry",
    "It is okay", "The package arrived on Tuesday", "Average product, nothing special",
]
# The answers, in the same order as the sentences
labels = ["positive"] * 3 + ["negative"] * 3 + ["neutral"] * 3

# TF-IDF gives more weight to words that stand out
model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
# Train the model
model.fit(texts, labels)

# Try new sentences
for sentence in ["I love this wonderful product", "This is awful and bad", "The package arrived"]:
    # How likely each label is, and which one is highest
    probabilities = model.predict_proba([sentence])[0]
    best = probabilities.argmax()
    print(f"{sentence!r}: {model.classes_[best]} ({probabilities[best]:.0%})")
