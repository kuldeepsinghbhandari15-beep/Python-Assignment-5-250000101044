# Question 27: Display the current file pointer position using tell()

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as f:
    print("Initial position:", f.tell())
    f.read(5)
    print("After reading 5 characters:", f.tell())
    f.readline()
    print("After reading rest of the line:", f.tell())
