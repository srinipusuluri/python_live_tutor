r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R6: R6. Clean messy data

❓ Interview question: You receive a messy dataset with duplicates and missing
values. How do you clean it?  ✅ Answer: Load it into a pandas DataFrame,
remove duplicate rows, then handle missing values by filling (median for
numbers, a label for text) or dropping, depending on the business rule. Check
the result with isna().sum() and document your choices.

Run:  python A7_R6_clean_messy_data.py

Expected output:
      name   age     city
    0  Ana  25.0   Dallas
    1   Bo  28.0    Plano
    3   Cy  31.0  Unknown
    Missing values left: 0
"""

import pandas as pd

df = pd.DataFrame({
    "name": ["Ana", "Bo", "Bo", "Cy"],
    "age":  [25, None, None, 31],
    "city": ["Dallas", "Plano", "Plano", None],
})

df = df.drop_duplicates()
df["age"] = df["age"].fillna(df["age"].median())
df["city"] = df["city"].fillna("Unknown")

print(df)
print("Missing values left:", df.isna().sum().sum())
