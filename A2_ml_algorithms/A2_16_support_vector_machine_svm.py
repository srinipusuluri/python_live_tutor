r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 16: 16. Support Vector Machine (SVM)

An SVM finds the boundary that separates classes with the widest possible gap.
Kernels let the boundary curve.

Run:  python A2_16_support_vector_machine_svm.py

Expected output:
    Test accuracy: 0.982
    First 5 predictions: ['malignant', 'benign', 'malignant', 'benign', 'malignant']
"""

# SUPPORT VECTOR MACHINE: draw the boundary with the widest gap between classes
# Tools for data, splitting, scaling and the SVM
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

# Keep 20% aside for testing
data = load_breast_cancer()                         # tumor measurements: 2 classes
X_train, X_test, y_train, y_test = train_test_split(
    # target 0 = malignant, 1 = benign
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target)

# Change these and run again
C_value = 1.0   # INPUT: C (higher = fewer training mistakes allowed)
show_count = 5  # INPUT: How many predictions to show

# SVM is sensitive to scale, so standardize the columns first
# Scale first, then classify, as one pipeline
model = make_pipeline(StandardScaler(), SVC(kernel="rbf", C=C_value))
# The scaler learns from the training rows only, which avoids leakage
model.fit(X_train, y_train)
# Measure accuracy and show a few predictions
print("Test accuracy:", round(model.score(X_test, y_test), 3))
# Turn the 0 and 1 answers back into readable names
print(f"First {show_count} predictions:", [str(data.target_names[p]) for p in model.predict(X_test[:show_count])])
