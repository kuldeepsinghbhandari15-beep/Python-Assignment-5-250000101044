# Question 15: Append additional text to an existing file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "a") as f:
    f.write("This line was appended.\n")
with open("sample.txt") as f:
    print(f.read())
