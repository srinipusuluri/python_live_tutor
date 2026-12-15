r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 15: 15. K-Nearest Neighbors (KNN)

KNN classifies a new item by looking at the k most similar examples it has
stored and taking the majority answer.

Run:  python A2_15_k_nearest_neighbors_knn.py

Expected output:
    [155, 8] -> apple
"""

# K-NEAREST NEIGHBORS: look at the k closest examples and copy the majority
# Bring in the KNN model
from sklearn.neighbors import KNeighborsClassifier

# [weight in grams, skin smoothness 0-10]
# Each fruit has two measurements and a name
fruits = [[150, 9], [170, 8], [160, 9], [130, 3], [120, 2], [140, 3]]
# names[i] is the label for fruits[i]
names = ["apple", "apple", "apple", "orange", "orange", "orange"]

# Create the model and give it the examples
model = KNeighborsClassifier(n_neighbors=3)         # ask the 3 nearest neighbors
model.fit(fruits, names)                            # KNN simply remembers the data

# Describe a new fruit, then run again
weight = 155     # INPUT: Weight (grams)
smoothness = 8   # INPUT: Skin smoothness (0-10)

# n_neighbors=3 means the majority of 3 wins
new_fruit = [weight, smoothness]
# predict() returns a list, so [0] takes the one answer
print(new_fruit, "->", model.predict([new_fruit])[0])
