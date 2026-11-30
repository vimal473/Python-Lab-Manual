"""
Write a program to demonstrate string operations including slicing
formatting and built-in string functions.
"""

s = input("Enter a string: ")

print("\n------Original String------")
print("String:", s)

print("\n------String Slicing------")
print("First Character:", s[0])
print("Last Character:", s[-1])
print("First 5 Characters:", s[:5])
print("Last 5 Characters:", s[-5:])
print("Reverse String:", s[::-1])

print("\n------String Formatting------")
print("Welcome, {}".format(s))
print(f"Hello, {s}")
