# Write a program to find the sum of digits of a number using a while loop.

num = 1234
total = 0

while num > 0:
    rem = num % 10
    total = total + rem
    num = num // 10

print("Sum of digits is:", total)
