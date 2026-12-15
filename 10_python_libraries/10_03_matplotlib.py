r"""Python Zero-to-Practice | 10 Python libraries | Lesson 03: Matplotlib

Matplotlib creates charts and visualizations. pyplot is its commonly used
plotting interface. This example shows ten commonly used functions, and the
charts appear below the output.

Run:  python 10_03_matplotlib.py

Expected output:
    Drew 4 charts
"""

import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [10, 15, 12, 18]

plt.figure(figsize=(9, 6))                   # 1. figure(): new chart canvas
plt.subplot(2, 2, 1)                         # 2. subplot(): several charts in one
plt.plot(months, sales, label="Sales")       # 3. plot(): line chart
plt.title("Line")                            # 4. title(): chart heading
plt.legend()                                 # 5. legend(): explain the lines
plt.subplot(2, 2, 2)
plt.bar(months, sales)                       # 6. bar(): bar chart
plt.xlabel("Month")                          # 7. xlabel(): name the x-axis
plt.ylabel("Units")                          # 8. ylabel(): name the y-axis
plt.subplot(2, 2, 3)
plt.scatter([1, 2, 3, 4], sales)             # 9. scatter(): dots
plt.subplot(2, 2, 4)
plt.hist([5, 7, 7, 8, 8, 8, 9, 10], bins=5)  # 10. hist(): distribution
plt.tight_layout()
plt.show()
print("Drew 4 charts")
