# Write a program to create a DataFrame from CSV or Excel files.

import pandas as pd

f = open("students.csv", "w")
f.write("Name,Age,Marks\n")
f.write("Rahul,20,80\n")
f.write("Amit,21,65\n")
f.write("Priya,20,90\n")
f.close()

df = pd.read_csv("students.csv")
print(df)
