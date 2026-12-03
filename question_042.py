# Question 42: Display the name and other available information of a file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

import os, time

name = "sample.txt"
info = os.stat(name)
print("File name:", os.path.basename(name))
print("Absolute path:", os.path.abspath(name))
print("Size (bytes):", info.st_size)
print("Last modified:", time.ctime(info.st_mtime))
print("Last accessed:", time.ctime(info.st_atime))
