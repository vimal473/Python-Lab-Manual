"""
Write a program to illustrate the use of different data types and type
casting.
"""

a = int(input("Enter Integer: "))
b = float(input("Enter Float Value: "))
c = input("Enter String Value: ")
d = list(map(int, input("Enter List Value: ").split()))

print("\n------Original Value------")
print("Integer:", a)
print("Float:", b)
print("String:", c)
print("List:", d)

print("\n------After Type Casting------")
print("Int to Float:", float(a))
print("Float to Int:", int(b))
print("Int to String:", str(a))
print("List to Tuple:", tuple(d))
