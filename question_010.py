# Question 10: Display the contents of a file in reverse order of lines

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
for line in reversed(lines):
    print(line, end="")
