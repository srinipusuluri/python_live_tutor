r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 13: 13. Decision Tree

A decision tree asks a series of yes/no questions until it reaches an answer.
Here it learns when you can play outside, using homework, temperature and
rain.

Run:  python A2_13_decision_tree.py

Expected output:
    Example output:
    |--- homework_done <= 0.50
    |   |--- class: no
    |--- homework_done >  0.50
    |   |--- temperature <= 95.50
    |   |   |--- raining <= 0.50
    |   |   |   |--- class: yes
    |   |   |--- raining >  0.50
    |   |   |   |--- class: no
    |   |--- temperature >  95.50
    |   |   |--- class: no

    raining=0, homework_done=1, temp=78 -> play: yes
"""

# DECISION TREE: a chain of yes/no questions that you can read
# Question for today: can I play outside?
from sklearn.tree import DecisionTreeClassifier, export_text

# Each row is one past day: [raining (1=yes), homework done (1=yes), temperature in F]
days = [
    [0, 1, 72], [0, 1, 85], [0, 1, 65], [0, 1, 90],     # dry, homework done, comfortable
    [1, 1, 70], [1, 1, 80], [1, 0, 75],                 # rainy days
    [0, 0, 68], [0, 0, 82], [0, 0, 74],                 # homework not finished
    [0, 1, 101], [0, 1, 105],                           # too hot
]
# What happened on each of those days, in the same order
played = ["yes", "yes", "yes", "yes",
          "no", "no", "no",
          "no", "no", "no",
          "no", "no"]

model = DecisionTreeClassifier(random_state=42)     # the tree chooses its own questions
model.fit(days, played)                             # learn from the past days

# Show the questions the tree learned
print(export_text(model, feature_names=["raining", "homework_done", "temperature"]))

# Describe today, then run again
raining = 0         # INPUT: Raining? (1 = yes, 0 = no)
homework_done = 1   # INPUT: Homework done? (1 = yes, 0 = no)
temperature = 78    # INPUT: Temperature (F)

answer = model.predict([[raining, homework_done, temperature]])[0]
print(f"raining={raining}, homework_done={homework_done}, temp={temperature} -> play: {answer}")
