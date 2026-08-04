import numpy as np

# Generate Random Grades
np.random.seed(567)
grades = np.random.randint(0, 21, size=100)
print("Grades Achieved:\n", grades)
print("--------------------------------------------")

# Statistical Calculations
print("Mean:\n", np.mean(grades))
print("Minimum:\n", np.min(grades))
print("Maximum:\n", np.max(grades))
print("Standard of Deviation:\n", np.std(grades))
print("--------------------------------------------")

# Proportion of Acceptance
passed = grades[grades >= 10]
print("Passed Grades Above 10:\n", passed)
print("--------------------------------------------")
print("Proportion of Passed Grades:\n", len(passed)/len(grades))
print("--------------------------------------------")

# High Grades
High = grades[grades>17]
print("High Grades:\n", High)
print("--------------------------------------------")
print("Sorted Grades:\n", np.sort(grades))
