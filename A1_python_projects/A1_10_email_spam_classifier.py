r"""Python Zero-to-Practice | A1 Python projects | Lesson 10: 10. Email Spam Classifier

Classify messages as spam or legitimate with a Naive Bayes model that learns
from labeled examples.

Run:  python A1_10_email_spam_classifier.py

Expected output:
    'Win free cash now' -> Spam
    'Can we meet for lunch tomorrow' -> Not Spam
"""

# Tools to count words and learn from the counts
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# Training examples: the first 6 are spam, the last 6 are normal
messages = [
    "Win a free prize now", "Claim your free reward today", "Urgent: you won cash, click here",
    "Cheap loans approved instantly", "Free entry, win money now", "Limited offer, buy now",
    "Meeting moved to 3 pm", "Can you review my report", "Lunch tomorrow with the team",
    "Here are the notes from class", "Please send the project files", "Happy birthday, see you soon",
]
# One answer for each message (ham means not spam)
labels = ["spam"] * 6 + ["ham"] * 6

# Chain the two steps: count the words, then classify
model = make_pipeline(CountVectorizer(), MultinomialNB())
# Train on the examples
model.fit(messages, labels)

# Test with two new messages
for text in ["Win free cash now", "Can we meet for lunch tomorrow"]:
    result = model.predict([text])[0]
    print(f"{text!r} -> {'Spam' if result == 'spam' else 'Not Spam'}")
