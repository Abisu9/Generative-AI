# Program to handle missing values using Pandas (fill or drop)

import pandas as pd
import numpy as np

# Creating dataset with missing values
data = {
    "Name": ["Aarav", "Sita", "Ram", None, "Nisha"],
    "Age": [20, np.nan, 19, 22, 21],
    "Marks": [85, 90, np.nan, 65, None]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 1. Filling missing values
df_filled = df.copy()
df_filled["Age"] = df_filled["Age"].fillna(df_filled["Age"].mean())
df_filled["Marks"] = df_filled["Marks"].fillna(df_filled["Marks"].mean())
df_filled["Name"] = df_filled["Name"].fillna("Unknown")

print("\nDataFrame after filling missing values:")
print(df_filled)

# 2. Dropping missing values
df_dropped = df.dropna()

print("\nDataFrame after dropping missing values:")
print(df_dropped)