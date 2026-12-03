# Question 48: Demonstrate os.path.exists() and os.path.getsize()

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os

name = "sample.txt"
if os.path.exists(name):
    print(f"{name} exists, size = {os.path.getsize(name)} bytes")
else:
    print("File does not exist.")
