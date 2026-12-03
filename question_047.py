# Question 47: Check whether a specified path is a file or directory

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os

for path in ("sample.txt", ".", "missing"):
    if os.path.isfile(path):
        print(path, "-> is a file")
    elif os.path.isdir(path):
        print(path, "-> is a directory")
    else:
        print(path, "-> does not exist")
