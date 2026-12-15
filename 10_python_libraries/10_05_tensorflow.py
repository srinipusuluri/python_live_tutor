r"""Python Zero-to-Practice | 10 Python libraries | Lesson 05: TensorFlow

TensorFlow is a machine-learning framework used to build and train models,
including neural networks. This example shows ten commonly used APIs and runs
in Google Colab.

Run:  python 10_05_tensorflow.py

Expected output:
    [[0. 0.]
     [0. 0.]]
    [1. 2. 3. 4.]
    [[ 7. 10.]
     [15. 22.]]
    2.5
    4.0
    Training finished
"""

import tensorflow as tf

a = tf.constant([[1.0, 2.0], [3.0, 4.0]])     # 1. constant(): fixed tensor
w = tf.Variable(2.0)                          # 2. Variable(): value that can change
print(tf.zeros([2, 2]).numpy())               # 3. zeros(): tensor of zeros
print(tf.reshape(a, [4]).numpy())             # 4. reshape(): change the shape
print(tf.matmul(a, a).numpy())                # 5. matmul(): matrix multiply
print(tf.reduce_mean(a).numpy())              # 6. reduce_mean(): average
with tf.GradientTape() as tape:               # 7. GradientTape(): gradients
    loss = w * w
print(tape.gradient(loss, w).numpy())
model = tf.keras.Sequential([                 # 8. Sequential(): stack layers
    tf.keras.layers.Input(shape=(1,)),
    tf.keras.layers.Dense(1),                 # 9. Dense(): connected layer
])
model.compile(optimizer="adam", loss="mse")   # 10. compile(): set how to learn
model.fit(tf.constant([[1.0], [2.0]]), tf.constant([[2.0], [4.0]]), epochs=2, verbose=0)
print("Training finished")
