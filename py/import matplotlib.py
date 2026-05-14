import matplotlib.pyplot as plt

# Student names
students = ["Aarav", "Sita", "Ramesh", "Nisha", "Kiran"]

# Marks of students
marks = [85, 92, 78, 88, 95]

# Create bar chart
plt.bar(students, marks)

# Add title and labels
plt.title("Marks Comparison of Five Students")
plt.xlabel("Students")
plt.ylabel("Marks")

# Show the chart
plt.show()