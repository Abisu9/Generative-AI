# Program to group student data by category and find average marks using GroupBy

import pandas as pd

# Student data
data = {
    "Name": ["Aarav", "Sita", "Ram", "Nisha", "Suman", "Gita"],
    "Category": ["Science", "Commerce", "Science", "Arts", "Commerce", "Arts"],
    "Marks": [85, 90, 78, 88, 72, 80]
}

# Creating DataFrame
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# Grouping by Category and calculating average marks
avg_marks = df.groupby("Category")["Marks"].mean()

print("\nAverage Marks by Category:")
print(avg_marks)