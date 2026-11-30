"""
Write a program to create a dictionary and demonstrate dictionary
methods and iteration.
"""

d = {}
d["Name"] = input("Enter Name: ")
d["Age"] = input("Enter Age: ")

print(d)

for i in d:
    print(i, ":", d[i])
