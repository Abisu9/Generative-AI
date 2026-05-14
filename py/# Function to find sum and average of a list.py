# Function to find sum and average of a list

def calculate_sum_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return total, average

# Taking input from user
nums = list(map(int, input("Enter numbers  ").split()))

# Calling the function
total, avg = calculate_sum_average(nums)

# Displaying results
print("Sum:", total)
print("Average:", avg)