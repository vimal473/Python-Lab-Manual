# Write a program to demonstrate the use of assert statement.

a = 10
assert a > 0
print("Assertion passed, a is positive")

b = -5
try:
    assert b > 0, "b must be positive"
    print("This line will not run")
except AssertionError as e:
    print("AssertionError:", e)
