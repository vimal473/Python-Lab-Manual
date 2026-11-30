# Write a program to demonstrate different import mechanisms in Python.

import math
print("Square root:", math.sqrt(16))

import math as m
print("Power:", m.pow(2, 3))

from math import factorial
print("Factorial:", factorial(5))

from math import *
print("Value of pi:", pi)
