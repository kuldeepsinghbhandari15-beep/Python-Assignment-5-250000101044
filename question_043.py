# Question 43: Rename an existing file using the os module

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os

os.rename("sample.txt", "renamed.txt")
print("sample.txt renamed to renamed.txt")
print("renamed.txt exists?", os.path.exists("renamed.txt"))
