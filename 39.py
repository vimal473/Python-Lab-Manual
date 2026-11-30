# Practical 39: Read and write data using different file modes
with open("sample.txt", "w") as file:
    file.write("First line\n")
with open("sample.txt", "a") as file:
    file.write("Second line\n")
with open("sample.txt", "r") as file:
    print(file.read())
with open("sample.txt", "r+") as file:
    file.seek(0)
    print("First line using r+:", file.readline())
