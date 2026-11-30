"""
Write a program to extract specific information from a text file using
regular expressions.
"""

import re

f = open("data.txt", "w")
f.write("Name: Rahul, Phone: 9876543210\n")
f.write("Email: rahul@gmail.com\n")
f.write("Name: Amit, Phone: 9123456780\n")
f.close()

f = open("data.txt", "r")
content = f.read()
f.close()

phones = re.findall("[0-9]{10}", content)
emails = re.findall("[a-z]+@[a-z]+[.][a-z]+", content)

print("Phone numbers:", phones)
print("Emails:", emails)
