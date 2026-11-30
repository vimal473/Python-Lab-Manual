"""
Write a program to demonstrate different types of errors and
exceptions in Python.
"""

try:
    print(10 / 0)
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)

try:
    num = int("abc")
except ValueError as e:
    print("ValueError:", e)

try:
    print(10 + "5")
except TypeError as e:
    print("TypeError:", e)

try:
    lst = [1, 2, 3]
    print(lst[5])
except IndexError as e:
    print("IndexError:", e)

try:
    print(x)
except NameError as e:
    print("NameError:", e)
