"""
Write a program to define and use user-defined functions with
different types of arguments.
"""

def func1(a, b):
    print("a:", a, "b:", b)

def func2(name="Guest"):
    print("Hello", name)

def func3(*args, **kwargs):
    print("Numbers:", args)
    print("Details:", kwargs)

func1(10, 20)
func1(b=50, a=40)
func2()
func3(1, 2, 3, x=99)
