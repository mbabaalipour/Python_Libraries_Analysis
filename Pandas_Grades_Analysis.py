# Create a file named grades.csv for final

with open("grades.csv", "w", encoding="utf-8") as f:
    f.write("name,major,age,grade\nAli,Math,21,18.5\nSara,Biology,22,14.2\nReza,Math,20,11.8\nNilo,Physics,23,19.3\nZahra,Biology,22,9.7")

import pandas as pd

# 1. Read the file
df = pd.read_csv("grades.csv")


# 2. Initial Analysis Of Data
print(df)
print("---------------------------------------------")
print(df.head())
print("---------------------------------------------")
print(df.tail())
print("---------------------------------------------")
print(df.describe())
print("---------------------------------------------")

# Average Of Grades
print("Average of Grades:\n", df.groupby("major")["grade"].mean())
print("---------------------------------------------")

print("Number of Each Group:\n", df.groupby("major")["name"].count())
print("---------------------------------------------")

# Filtering Students' Grades Which are less Than 12
print("Students Filtered:\n", df[df["grade"] < 12])
print("---------------------------------------------")

# Adding The column "Acceptance Status"
df["status"] = ["Failed" if s < 12 else "Accepted" for s in df["grade"]]
print(df)