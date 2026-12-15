r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 20: 20. CNN: Triangles vs Squares

A Convolutional Neural Network (CNN) learns visual patterns such as edges and
corners. The program draws its own triangles and squares, then learns to tell
them apart. Runs in Google Colab.

Run:  python A2_20_cnn_triangles_vs_squares.py

Expected output:
    Test accuracy: 1.0
    Predicted: ['triangle', 'triangle', 'square', 'square', 'triangle']
    Actual:    ['triangle', 'triangle', 'square', 'square', 'triangle']
"""

# CNN FOR IMAGES: tell triangles from squares. We draw our own pictures, so no downloads.
# numpy makes the pictures, TensorFlow learns from them
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers

# Fixed seeds make the results repeatable
tf.keras.utils.set_random_seed(42)
rng = np.random.default_rng(42)

def make_shape(label):
    """Draw one 28x28 black image with a white square (0) or triangle (1)."""
    # Start with a black picture
    img = np.zeros((28, 28), dtype="float32")
    size = int(rng.integers(10, 20))                # random size
    top = int(rng.integers(0, 28 - size))           # random position
    left = int(rng.integers(0, 28 - size))
    # Paint the shape one row at a time
    for row in range(size):
        if label == 0:                              # square: every row is full width
            img[top + row, left:left + size] = 1.0
        else:                                       # triangle: rows get wider going down
            half = (row + 1) // 2
            middle = left + size // 2
            img[top + row, max(middle - half, 0):middle + half + 1] = 1.0
    return img

# Make many pictures together with their correct answers
def make_data(count):
    y = rng.integers(0, 2, count)                   # random labels
    X = np.array([make_shape(label) for label in y])
    return X[..., None], y                          # add the colour channel

# 2000 pictures to learn from, 400 to test with
# Separate pictures for learning and for testing
X_train, y_train = make_data(2000)
X_test, y_test = make_data(400)

# Build the network layer by layer
# Change these, then run again
passes = 5       # INPUT: Training passes (epochs)
show_count = 5   # INPUT: How many test pictures to check

model = tf.keras.Sequential([
    layers.Input(shape=(28, 28, 1)),
    layers.Conv2D(16, 3, activation="relu"),        # finds edges and corners
    layers.MaxPooling2D(),                          # shrinks the image, keeps key features
    layers.Conv2D(32, 3, activation="relu"),        # combines edges into shapes
    layers.MaxPooling2D(),
    # Turn the feature maps into one long list
    layers.Flatten(),
    # Combine the features before the final decision
    layers.Dense(32, activation="relu"),
    layers.Dense(1, activation="sigmoid"),          # near 0 = square, near 1 = triangle
])
# Set up learning, then train for 5 passes
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
# batch_size=32 updates the weights after every 32 pictures
model.fit(X_train, y_train, epochs=passes, batch_size=32, verbose=2)

# Check the results on pictures it has not seen
print("Test accuracy:", round(model.evaluate(X_test, y_test, verbose=0)[1], 3))
names = ["square", "triangle"]
# Compare the first five guesses with the truth
predictions = model.predict(X_test[:show_count], verbose=0)[:, 0]
print("Predicted:", [names[int(p > 0.5)] for p in predictions])
print("Actual:   ", [names[label] for label in y_test[:show_count]])
