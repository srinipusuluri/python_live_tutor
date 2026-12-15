r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R3: R3. Most common words

❓ Interview question: How would you find the most frequent words in a text?  ✅
Answer: Normalize the text (lowercase, split into words), count with
collections.Counter and call most_common(n). Counter is a dictionary subclass
built for counting and runs in linear time.

Run:  python A7_R3_most_common_words.py

Expected output:
    [('the', 3), ('and', 2), ('cat', 1)]
    3 0
"""

from collections import Counter

text = "The cat and the hat and the bat"
words = text.lower().split()
counts = Counter(words)

print(counts.most_common(3))
print(counts["the"], counts["dog"])     # missing words count as 0
