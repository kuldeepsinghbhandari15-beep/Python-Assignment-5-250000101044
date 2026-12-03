# Question 5: Read all lines of a file using readlines()

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
print(lines)
for line in lines:
    print(line, end="")
