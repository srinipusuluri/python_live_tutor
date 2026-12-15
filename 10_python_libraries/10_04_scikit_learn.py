r"""Python Zero-to-Practice | 10 Python libraries | Lesson 04: Scikit-learn

Scikit-learn provides classical machine-learning tools for preprocessing,
model training, evaluation and prediction. This example shows ten commonly
used tools.

Run:  python 10_04_scikit_learn.py

Expected output:
    Accuracy: 0.933
    [[10  0  0]
     [ 0  9  1]
     [ 0  1  9]]
    Cross-validation: 0.96
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

X, y = load_iris(return_X_y=True)                       # 1. load_iris(): sample data
X_train, X_test, y_train, y_test = train_test_split(    # 2. train_test_split(): split data
    X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()                               # 3. StandardScaler(): same scale
scaler.fit_transform(X_train)                           # 4. fit_transform(): learn and apply
model = make_pipeline(StandardScaler(),                 # 5. make_pipeline(): chain steps
                      LogisticRegression())
model.fit(X_train, y_train)                             # 6. fit(): train
predictions = model.predict(X_test)                     # 7. predict(): predict labels
print("Accuracy:", round(accuracy_score(y_test, predictions), 3))  # 8. accuracy_score()
print(confusion_matrix(y_test, predictions))            # 9. confusion_matrix(): where it erred
scores = cross_val_score(model, X, y, cv=5)             # 10. cross_val_score(): test 5 ways
print("Cross-validation:", round(scores.mean(), 3))
