"""
Write a program to illustrate variable scope using local global and
nonlocal variables.
"""

a = 10

def outer():
    b = 20

    def inner():
        global a
        nonlocal b

        c = 30
        a = 50
        b = 100

        print("Local:", c)
        print("Nonlocal:", b)
        print("Global inside:", a)

    inner()
    print("Nonlocal outside:", b)

print("Global before:", a)
outer()
print("Global after:", a)
