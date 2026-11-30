# Practical 40: File pointer operations using seek and tell
with open("pointer_demo.txt", "w+") as file:
    file.write("Python File Handling")
    print("Position after writing:", file.tell())
    file.seek(0)
    print("Position after seek:", file.tell())
    print("Content:", file.read())
    print("Position at end:", file.tell())
