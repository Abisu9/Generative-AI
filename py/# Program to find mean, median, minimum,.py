# Program to find mean, median, minimum, and maximum of a NumPy array

import numpy as np

# Taking input from user
nums = list(map(int, input("Enter array elements separated by space: ").split()))

# Creating NumPy array
arr = np.array(nums)

# Calculations
mean_value = np.mean(arr)
median_value = np.median(arr)
min_value = np.min(arr)
max_value = np.max(arr)

# Display results
print("Array:", arr)
print("Mean:", mean_value)
print("Median:", median_value)
print("Minimum:", min_value)
print("Maximum:", max_value)