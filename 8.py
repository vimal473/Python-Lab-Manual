# Write a program to explain mutable and immutable objects in Python.

a = "apple"
print("String:", a)
print("ID of a:", id(a))
a = a + " pie"
print("String after change:", a)
print("ID of a:", id(a))

print()

lst = [1, 2, 3]
print("List:", lst)
print("ID of lst:", id(lst))
lst.append(4)
print("List after change:", lst)
print("ID of lst:", id(lst))
