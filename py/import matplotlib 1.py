import matplotlib.pyplot as plt

# Marks of students
marks = [45, 67, 89, 56, 72, 88, 91, 60, 73, 85, 77, 69, 95, 82, 58]

# Create histogram
plt.hist(marks, bins=5)

# Add title and labels
plt.title("Distribution of Student Marks")
plt.xlabel("Marks Range")
plt.ylabel("Number of Students")

# Show the plot
plt.show()