# Write a program to copy, move and delete files using shutil module.

import shutil
import os

f = open("file1.txt", "w")
f.write("Hello Python")
f.close()

shutil.copy("file1.txt", "file2.txt")
print("File copied")

os.mkdir("backup")
shutil.move("file2.txt", "backup/file2.txt")
print("File moved")

os.remove("file1.txt")
shutil.rmtree("backup")
print("Files deleted")
