# Write a program to perform basic data analysis using Pandas DataFrame.

import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Priya", "Neha"],
    "Age": [20, 21, 20, 22],
    "Marks": [80, 65, 90, 75]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

print("\nFirst 2 rows:")
print(df.head(2))

print("\nAverage marks:", df["Marks"].mean())
print("Highest marks:", df["Marks"].max())
print("Lowest marks:", df["Marks"].min())

print("\nSummary:")
print(df.describe())
