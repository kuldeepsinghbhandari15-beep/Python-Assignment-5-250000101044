# Question 17: Copy the contents of one text file into another file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as src, open("copy.txt", "w") as dst:
    dst.write(src.read())
print(open("copy.txt").read())
