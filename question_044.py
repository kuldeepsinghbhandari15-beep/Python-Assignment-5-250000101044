# Question 44: Delete an existing file using the os module

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os

if os.path.exists("sample.txt"):
    os.remove("sample.txt")
    print("sample.txt deleted.")
else:
    print("File not found.")
