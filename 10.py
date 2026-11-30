# Write a program to demonstrate recursion using factorial or Fibonacci series.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

num = 5
ans = factorial(num)
print("Factorial of", num, "is", ans)
