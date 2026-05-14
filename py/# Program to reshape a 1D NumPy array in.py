# Program to reshape a 1D NumPy array into 2D arrays (3×4 and 4×3)

import numpy as np

# Create a 1D array with 12 elements
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

print("Original 1D array:")
print(arr)

# Reshape into 3x4
arr_3x4 = arr.reshape(3, 4)
print("\nReshaped to 3x4:")
print(arr_3x4)

# Reshape into 4x3
arr_4x3 = arr.reshape(4, 3)
print("\nReshaped to 4x3:")
print(arr_4x3)