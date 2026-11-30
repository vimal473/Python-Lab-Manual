# Write a program to demonstrate basic regular expression pattern matching.

import re

text = "I have 2 apples and 5 mangoes"

if re.search("apples", text):
    print("Word 'apples' found")
else:
    print("Word 'apples' not found")

print("Numbers:", re.findall("[0-9]+", text))

print("Words:", re.findall("[a-z]+", text))
