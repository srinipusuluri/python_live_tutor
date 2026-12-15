r"""Python Zero-to-Practice | A3 AI projects | Lesson 23: 23. Handwritten Digit Recognition

Recognize handwritten numbers from 0–9 with a small neural network trained on
the MNIST dataset.

Run:  python A3_23_handwritten_digit_recognition.py

Expected output:
    Example output:
    Epoch 3/3 ... accuracy: 0.9689
    Test accuracy: 97.45%
    Recognized digit: 7 | actual: 7
"""

# pip install tensorflow numpy
# numpy handles arrays, TensorFlow builds neural networks
import numpy as np
import tensorflow as tf

# MNIST is 70,000 small pictures of handwritten digits
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0       # scale pixels to 0-1

# The layers: flatten the picture, learn patterns, choose a digit
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(28, 28)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10, activation="softmax"),     # one output per digit
])
# Choose how the model learns and what to measure
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
# Train: epochs=3 means three passes over the data
model.fit(x_train, y_train, epochs=3, verbose=2)

# Check it on pictures it has never seen
loss, accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"Test accuracy: {accuracy:.2%}")

# Recognize one picture and compare with the right answer
prediction = model.predict(x_test[:1], verbose=0)
print("Recognized digit:", int(np.argmax(prediction[0])), "| actual:", int(y_test[0]))
