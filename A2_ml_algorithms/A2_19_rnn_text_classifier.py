r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 19: 19. RNN Text Classifier

A Recurrent Neural Network (RNN) reads a sentence word by word and keeps a
memory of what came before. Here it labels sentences positive or negative.
Runs in Google Colab.

Run:  python A2_19_rnn_text_classifier.py

Expected output:
    Training accuracy: 1.0
    'i love this story' -> positive
    'this movie is boring' -> negative
"""

# RNN FOR TEXT: a Recurrent Neural Network reads words one at a time and remembers context
# numpy for data, TensorFlow for the neural network
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers

tf.keras.utils.set_random_seed(42)                  # repeatable results

# Six positive sentences, then six negative ones
texts = ["i love this movie", "this film is great", "what a wonderful story",
         "i really enjoyed it", "amazing and fun", "the acting is good",
         "i hate this movie", "this film is awful", "what a terrible story",
         "i really disliked it", "boring and slow", "the acting is bad"]
labels = np.array([1] * 6 + [0] * 6)                # 1 = positive, 0 = negative

# Step 1: turn each word into a number and pad every sentence to 6 words
# Words become numbers; short sentences are padded with zeros
vectorize = layers.TextVectorization(output_sequence_length=6)
vectorize.adapt(texts)
# X has one row per sentence and 6 columns
X = vectorize(np.array(texts))

# Step 2: build the network
model = tf.keras.Sequential([
    # Each input is a sentence of 6 word numbers
    layers.Input(shape=(6,)),
    layers.Embedding(input_dim=vectorize.vocabulary_size(), output_dim=16),  # word -> vector
    layers.SimpleRNN(16),                           # the memory: reads word by word
    # A single number: near 1 is positive, near 0 is negative
    layers.Dense(1, activation="sigmoid"),          # output between 0 and 1
])
# Choose how the network learns and what to measure
# Adam updates the weights; binary crossentropy measures the error
model.compile(optimizer=tf.keras.optimizers.Adam(0.01),
              loss="binary_crossentropy", metrics=["accuracy"])

# Step 3: train
# epochs=60 means the data is studied 60 times
model.fit(X, labels, epochs=60, verbose=0)
print("Training accuracy:", round(model.evaluate(X, labels, verbose=0)[1], 2))

# Step 4: try new sentences
# Predict: a score above 0.5 means positive
sentence_1 = "i love this story"      # INPUT: First sentence
sentence_2 = "this movie is boring"   # INPUT: Second sentence
tests = [sentence_1, sentence_2]
# Scores above 0.5 count as positive
for text, score in zip(tests, model.predict(vectorize(np.array(tests)), verbose=0)[:, 0]):
    print(f"'{text}' -> {'positive' if score > 0.5 else 'negative'}")
