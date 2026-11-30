# Write a program to demonstrate list dictionary and set comprehensions.

lst = [x * 2 for x in range(1, 6)]
print("List:", lst)

s = {x for x in [1, 2, 2, 3, 4, 4, 5]}
print("Set:", s)

d = {x: x * x for x in range(1, 4)}
print("Dictionary:", d)
