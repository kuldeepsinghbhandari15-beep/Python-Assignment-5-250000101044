# Question 49: Rename a text file and then display its contents

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os

os.rename("sample.txt", "renamed_sample.txt")
with open("renamed_sample.txt", "r") as f:
    print(f.read())
