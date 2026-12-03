# Question 46: Display all filenames present in a specified directory

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os

path = "."
for name in os.listdir(path):
    print(name)
