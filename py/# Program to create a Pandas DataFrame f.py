# Program to create a Pandas DataFrame for student details

import pandas as pd

# Student data
data = {
    "Name": ["Aarav", "Sita", "Ram", "Nisha"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 88]
}

# Creating DataFrame
df = pd.DataFrame(data)

# Display DataFrame
print(df)