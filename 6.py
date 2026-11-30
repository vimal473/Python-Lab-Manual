"""
Write a program to illustrate the use of tuples and sets with basic
operations.
"""

t = tuple(input("Enter tuple elements: ").split())
s = set(input("Enter set elements: ").split())

print("Tuple:", t)
print("First Element:", t[0])
print("Last Element:", t[-1])

print("Set:", s)
s.add("100")
print("After Add:", s)
s.remove("100")
print("After Remove:", s)
