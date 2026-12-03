# Question 21: Demonstrate opening a file in read mode (r)

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

f = open("sample.txt", "r")
print("Mode:", f.mode)
print(f.read())
f.close()
