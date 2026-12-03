# Question 2: Read the entire contents of a file using read()

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

f = open("sample.txt", "r")
content = f.read()
print(content)
f.close()
