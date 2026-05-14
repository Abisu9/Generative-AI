# Program to filter students who have marks greater than 75 using Pandas

import pandas as pd

# Student data
data = {
    "Name": ["Aarav", "Sita", "Ram", "Nisha", "Suman"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 78, 65, 72]
}

# Creating DataFrame
df = pd.DataFrame(data)

# Filtering students with marks > 75
filtered_df = df[df["Marks"] > 75]

# Display result
print("Students with marks greater than 75:")
print(filtered_df)