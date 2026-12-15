r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 18: 18. K-Means Clustering

K-Means groups similar points into k clusters without any labels. This is
unsupervised learning.

Run:  python A2_18_k_means_clustering.py

Expected output:
    Group 0: [[10, 30], [11, 28], [12, 35]]
    Group 1: [[3, 200], [2, 220], [4, 210]]
    Group 2: [[2, 20], [3, 25], [2, 22]]
    New customer [3, 24] -> group 2
"""

# K-MEANS CLUSTERING: group similar points with no labels (unsupervised learning)
# Bring in the clustering tool
from sklearn.cluster import KMeans

# [visits per month, average spend in dollars]
# Nine customers with different shopping habits
# No labels here: the model has to find the groups itself
customers = [[2, 20], [3, 25], [2, 22], [10, 30], [11, 28], [12, 35],
             [3, 200], [2, 220], [4, 210]]

# Change these and run again
number_of_groups = 3   # INPUT: Number of groups (1 to 9)
new_customer = [3, 24]   # INPUT: New customer [visits, spend]

# Each customer gets a group number
model = KMeans(n_clusters=number_of_groups, random_state=42, n_init=10)
# n_init=10 tries 10 starting positions and keeps the best
groups = model.fit_predict(customers)

# List who landed in each group
# Group numbers are just names; their order has no meaning
for group in range(number_of_groups):
    # Collect the customers that were given this group number
    members = [c for c, g in zip(customers, groups) if g == group]
    print(f"Group {group}: {members}")

# Which group does the new customer belong to?
print("New customer", new_customer, "-> group", model.predict([new_customer])[0])
