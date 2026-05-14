import matplotlib.pyplot as plt

# Labels for grades
grades = ["A", "B", "C", "D", "F"]

# Number of students in each grade
students = [10, 15, 8, 5, 2]

# Create pie chart
plt.pie(students, labels=grades, autopct='%1.1f%%')

# Add title
plt.title("Percentage Distribution of Grades")

# Show chart
plt.show()