# Write a program to generate random numbers using random module.

import random

print("Random float:", random.random())
print("Random integer (1 to 10):", random.randint(1, 10))
print("Random number from range:", random.randrange(0, 100, 5))

colors = ["Red", "Green", "Blue"]
print("Random choice:", random.choice(colors))

random.shuffle(colors)
print("List after shuffle:", colors)
