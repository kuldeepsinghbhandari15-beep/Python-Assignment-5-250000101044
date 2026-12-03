# Question 41: Check whether a specified file exists

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os

name = "sample.txt"
if os.path.exists(name):
    print(f"{name} exists.")
else:
    print(f"{name} does not exist.")
print("missing.txt exists?", os.path.exists("missing.txt"))
