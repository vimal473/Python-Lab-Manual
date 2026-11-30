"""
Write a program to generate a sequence of numbers using generator
functions and yield keyword.
"""

def count_up(n):
    i = 1
    while i <= n:
        yield i
        i = i + 1

print("Numbers from 1 to 5:")
for num in count_up(5):
    print(num)

gen = count_up(3)
print("Using next():")
print(next(gen))
print(next(gen))
print(next(gen))
