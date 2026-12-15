r"""Python Zero-to-Practice | A1 Python projects | Lesson 03: 03. Personal Expense Tracker

Record expenses, calculate totals and see where your money goes with a table
and a chart.

Run:  python A1_03_personal_expense_tracker.py

Expected output:
    Total spent: 104.5
    category
    Food         43.25
    Fun          40.00
    Transport    21.25
    Name: amount, dtype: float64
    Chart saved: expenses.png
"""

# pandas works with tables, matplotlib draws charts
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # draw to a file, no window needed
import matplotlib.pyplot as plt

# Each dictionary is one purchase
expenses = [
    {"date": "2026-12-01", "category": "Food",      "amount": 24.50},
    {"date": "2026-12-02", "category": "Transport", "amount": 12.00},
    {"date": "2026-12-03", "category": "Food",      "amount": 18.75},
    {"date": "2026-12-04", "category": "Fun",       "amount": 40.00},
    {"date": "2026-12-05", "category": "Transport", "amount": 9.25},
]
# Turn the list into a table (a DataFrame)
df = pd.DataFrame(expenses)
# Convert the date text into real dates
df["date"] = pd.to_datetime(df["date"])

# Add up the amount column
print("Total spent:", round(df["amount"].sum(), 2))
# Group rows by category and total each group, biggest first
by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False)
print(by_category)

by_category.plot(kind="bar", title="Spending by category")   # chart
# Label the chart, tidy the layout and save it
plt.ylabel("Dollars")
plt.tight_layout()
plt.savefig("expenses.png")
print("Chart saved: expenses.png")
