"""
Write a program to perform file and directory operations using os and
sys modules.
"""

import os
import sys

print("Current directory:", os.getcwd())

os.mkdir("test_folder")
print("Folder created")

f = open("test_folder/demo.txt", "w")
f.write("Hello Python")
f.close()

print("Files in folder:", os.listdir("test_folder"))
print("File exists:", os.path.exists("test_folder/demo.txt"))

os.remove("test_folder/demo.txt")
os.rmdir("test_folder")
print("File and folder removed")

print("Python version:", sys.version)
print("Platform:", sys.platform)
