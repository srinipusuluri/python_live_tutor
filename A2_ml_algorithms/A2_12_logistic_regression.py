r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 12: 12. Logistic Regression

Logistic regression predicts a yes or no answer. It turns the input into a
probability between 0 and 1. Here it predicts whether a customer will buy ice
cream from the temperature.

Run:  python A2_12_logistic_regression.py

Expected output:
    Example output:
    55 F -> does not buy (3% chance of buying)
    76 F -> buys (65% chance of buying)
    92 F -> buys (98% chance of buying)
"""

# LOGISTIC REGRESSION: answer yes or no (will a customer buy ice cream?)
from sklearn.linear_model import LogisticRegression

# Past customers: the temperature that day in F, and whether they bought
temperature = [[50], [55], [60], [65], [68], [72], [75], [78], [80], [85], [90], [95]]
bought      = [0,    0,    0,    0,    1,    0,    1,    0,    1,    1,    1,    1]   # 0 = no, 1 = yes

model = LogisticRegression()                       # learns an S-shaped probability curve
model.fit(temperature, bought)                     # find the curve that best matches

# Try a cool, a mild and a hot day (change the temperatures and run again)
temps = [55, 76, 92]   # INPUT: Temperatures to try (F)

for t in temps:
    chance = model.predict_proba([[t]])[0][1]      # probability of class 1 (buys)
    answer = "buys" if model.predict([[t]])[0] == 1 else "does not buy"
    print(f"{t} F -> {answer} ({chance:.0%} chance of buying)")
