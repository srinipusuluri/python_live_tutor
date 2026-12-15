r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 14: 14. Random Forest

A random forest trains many decision trees on random parts of the data and
lets them vote. Here the trees predict whether a student will pass an exam.

Run:  python A2_14_random_forest.py

Expected output:
    Example output:
    Test accuracy: 0.89
    What mattered:
      study hours: 70%
      sleep hours: 13%
      attendance: 10%
      shoe size: 6%
    7h study, 8h sleep, 90% attendance -> pass (98% of the vote)
"""

# RANDOM FOREST: many decision trees vote, which is usually more accurate than one
# Question for today: will a student pass the exam?
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Make 300 practice students (the seed gives the same students every run)
rng = np.random.default_rng(42)
study = rng.uniform(0, 10, 300)        # hours studied per day
sleep = rng.uniform(4, 10, 300)        # hours of sleep per night
attendance = rng.uniform(50, 100, 300) # percent of classes attended
shoe = rng.uniform(5, 12, 300)         # shoe size (it should not matter!)

# Studying, sleeping and attending all help; luck adds a little noise
points = study * 6 + sleep * 4 + attendance * 0.4 + rng.normal(0, 5, 300)
passed = np.where(points > 87, "pass", "fail")

X = np.column_stack([study, sleep, attendance, shoe])
X_train, X_test, y_train, y_test = train_test_split(X, passed, test_size=0.25, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)  # 100 trees
model.fit(X_train, y_train)            # each tree learns from a random sample
print("Test accuracy:", round(model.score(X_test, y_test), 2))

# Which facts mattered most to the trees?
print("What mattered:")
names = ["study hours", "sleep hours", "attendance", "shoe size"]
for importance, name in sorted(zip(model.feature_importances_, names), reverse=True):
    print(f"  {name}: {importance:.0%}")

# Describe a new student, then run again
study_hours = 7       # INPUT: Study hours per day
sleep_hours = 8       # INPUT: Sleep hours per night
attendance_pct = 90   # INPUT: Attendance (percent)
shoe_size = 8         # INPUT: Shoe size

# Ask the forest about this student
student = [study_hours, sleep_hours, attendance_pct, shoe_size]
chances = dict(zip(model.classes_, model.predict_proba([student])[0]))
answer = model.predict([student])[0]
print(f"{study_hours}h study, {sleep_hours}h sleep, {attendance_pct}% attendance -> {answer} ({chances[answer]:.0%} of the vote)")
