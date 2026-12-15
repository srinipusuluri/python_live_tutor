r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 17: 17. Naive Bayes

Naive Bayes uses probabilities of words in each class to classify text. It is
fast and works well with little data.

Run:  python A2_17_naive_bayes.py

Expected output:
    'great story loved it' -> positive
    'boring and terrible' -> negative
"""

# NAIVE BAYES: use word counts and probabilities to classify text
# One tool counts words, the other learns from the counts
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Three positive reviews followed by three negative ones
reviews = ["great movie loved it", "wonderful acting and great story",
           "loved the happy ending", "boring movie hated it",
           "terrible acting and weak story", "hated the slow ending"]
labels = ["positive"] * 3 + ["negative"] * 3

# Turn the reviews into numbers
vectorizer = CountVectorizer()                      # turns text into word counts
# fit_transform learns the vocabulary and counts each word
X = vectorizer.fit_transform(reviews)

# Train on those numbers
model = MultinomialNB()                             # learns how often words appear per class
# Learn which words are typical of each label
model.fit(X, labels)

# Count words in the new reviews the same way, then predict
review_1 = "great story loved it"   # INPUT: First review
review_2 = "boring and terrible"    # INPUT: Second review
new_reviews = [review_1, review_2]
# Use transform (not fit) so new text uses the same vocabulary
for text, label in zip(new_reviews, model.predict(vectorizer.transform(new_reviews))):
    print(f"'{text}' -> {label}")
