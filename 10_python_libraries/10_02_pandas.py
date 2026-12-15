r"""Python Zero-to-Practice | 10 Python libraries | Lesson 02: Pandas

Pandas is used to work with tabular data. A DataFrame is a labeled two-
dimensional table and a Series is a labeled one-dimensional sequence. This
example shows ten commonly used tools.

Run:  python 10_02_pandas.py

Expected output:
       name    city  score
    0  Maya  Dallas   92.0
    1  Arun  Frisco   85.0
    (3, 3)
    <class 'pandas.core.frame.DataFrame'>
    RangeIndex: 3 entries, 0 to 2
    Data columns (total 3 columns):
     #   Column  Non-Null Count  Dtype  
    ---  ------  --------------  -----  
     0   name    3 non-null      object 
     1   city    3 non-null      object 
     2   score   2 non-null      float64
    dtypes: float64(1), object(2)
    memory usage: 120.0+ bytes
    name     0
    city     0
    score    1
    dtype: int64
               score
    count   3.000000
    mean   82.333333
    std    11.239810
    min    70.000000
    25%    77.500000
    50%    85.000000
    75%    88.500000
    max    92.000000
       name    city  score
    0  Maya  Dallas   92.0
    1  Arun  Frisco   85.0
    2  Sara  Dallas   70.0
    city
    Dallas    81.0
    Frisco    85.0
    Name: score, dtype: float64
    city
    Dallas    2
    Frisco    1
    Name: count, dtype: int64
"""

import io
import pandas as pd

csv_text = "name,city,score\nMaya,Dallas,92\nArun,Frisco,85\nSara,Dallas,\n"
df = pd.read_csv(io.StringIO(csv_text))           # 1. read_csv(): load data
print(df.head(2))                                 # 2. head(): first rows
print(df.shape)                                   # 3. shape: rows and columns
df.info()                                         # 4. info(): column types
print(df.isna().sum())                            # 5. isna(): find missing values
df = df.fillna({"score": 70})                     # 6. fillna(): fill missing values
print(df.describe())                              # 7. describe(): number summary
print(df.sort_values("score", ascending=False))   # 8. sort_values(): sort rows
print(df.groupby("city")["score"].mean())         # 9. groupby(): summary per group
print(df["city"].value_counts())                  # 10. value_counts(): count values
