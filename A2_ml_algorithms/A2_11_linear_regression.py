r"""Python Zero-to-Practice | A2 ML algorithms | Lesson 11: 11. Linear Regression

Linear regression predicts a number by fitting the best straight line through
the data. Here it predicts a home price from the size of the house.

Run:  python A2_11_linear_regression.py

Expected output:
    Example output:
    Price per extra square foot: $189
    Starting price: $17,771
    Predicted price for 1600 sq ft: $320,524
    R-squared: 0.963
"""

# LINEAR REGRESSION: predict a number (home price) from another number (house size)
import numpy as np
from sklearn.linear_model import LinearRegression

# Homes that already sold
size = np.array([[800], [1000], [1200], [1500], [1800], [2200]])  # square feet: one row per home
price = np.array([170, 190, 265, 285, 385, 420])                  # sale price in thousands of dollars

model = LinearRegression()                         # fits the best straight line
model.fit(size, price)                             # learn the slope and starting point

# The slope is how much each extra square foot adds (x 1000 turns thousands into dollars)
print(f"Price per extra square foot: ${model.coef_[0] * 1000:,.0f}")
# The intercept is where the line starts, at 0 square feet
print(f"Starting price: ${model.intercept_ * 1000:,.0f}")

# Change this value and run again
house_size = 1600   # INPUT: House size (square feet)

# Predict a home the model has not seen (predict expects a list of rows)
new_price = model.predict([[house_size]])[0]
print(f"Predicted price for {house_size} sq ft: ${new_price * 1000:,.0f}")

# R-squared tells how much of the price pattern the line explains (1.0 is perfect)
print("R-squared:", round(model.score(size, price), 3))
