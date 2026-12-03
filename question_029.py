# Question 29: Read a file from a specified file pointer position

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

pos = 12
with open("sample.txt", "r") as f:
    f.seek(pos)
    print(f"Contents from position {pos}:")
    print(f.read())
