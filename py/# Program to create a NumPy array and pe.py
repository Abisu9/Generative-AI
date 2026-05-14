# Program to create a NumPy array and perform basic arithmetic operations

import numpy as np

# Taking input from user
nums1 = list(map(int, input("Enter first array elements: ").split()))
nums2 = list(map(int, input("Enter second array elements: ").split()))

# Creating NumPy arrays
array1 = np.array(nums1)
array2 = np.array(nums2)

# Checking if both arrays have same size
if array1.shape == array2.shape:

    # Performing operations
    addition = array1 + array2
    subtraction = array1 - array2
    multiplication = array1 * array2
    division = array1 / array2

    # Displaying results
    print("Array 1:", array1)
    print("Array 2:", array2)
    print("Addition:", addition)
    print("Subtraction:", subtraction)
    print("Multiplication:", multiplication)
    print("Division:", division)

else:
    print("Error: Both arrays must have the same number of elements.")