"""
Write a program to create and manipulate lists using indexing slicing
and list comprehensions.
"""

lst = list(map(int, input("Enter list elements: ").split()))

print("Original List:", lst)
print("First Element:", lst[0])
print("Last Element:", lst[-1])
print("First 3 Elements:", lst[:3])
print("Last 3 Elements:", lst[-3:])
print("Reverse List:", lst[::-1])

square = [x*x for x in lst]
print("Square List:", square)
