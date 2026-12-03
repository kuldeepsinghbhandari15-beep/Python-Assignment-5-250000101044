# Question 37: Display lines that start with a particular character

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

ch = "P"
with open("sample.txt", "r") as f:
    for line in f:
        if line.startswith(ch):
            print(line, end="")
