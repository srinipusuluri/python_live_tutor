r"""Python Zero-to-Practice | A1 Python projects | Lesson 09: 09. House Price Predictor

Predict house prices from a small sample dataset using linear regression.

Run:  python A1_09_house_price_predictor.py

Expected output:
    Predicted price: $315,463
    R-squared on training data: 0.9997
"""

# pandas holds the data, scikit-learn does the learning
import pandas as pd
from sklearn.linear_model import LinearRegression

# Example houses: size, bedrooms and the price each sold for
data = pd.DataFrame({
    "sqft":     [800, 1000, 1200, 1500, 1800, 2200],
    "bedrooms": [2, 2, 3, 3, 4, 4],
    "price":    [165000, 198000, 250000, 296000, 370000, 435000],
})
# The model learns how X relates to y
X = data[["sqft", "bedrooms"]]       # inputs (features)
y = data["price"]                    # value to predict (target)

# fit() is the training step
model = LinearRegression().fit(X, y)

# Ask about a house the model has not seen
new_house = pd.DataFrame({"sqft": [1600], "bedrooms": [3]})
print(f"Predicted price: ${model.predict(new_house)[0]:,.0f}")
# A score close to 1 means the line fits the examples well
print("R-squared on training data:", round(model.score(X, y), 4))
