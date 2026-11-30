# Write a program to demonstrate iterators and iterables in Python.

numbers = [10, 20, 30]

it = iter(numbers)

print("First :", next(it))
print("Second:", next(it))
print("Third :", next(it))

try:
    print(next(it))
except StopIteration:
    print("No more elements")

word = "Hi"
it2 = iter(word)
print(next(it2))
print(next(it2))
