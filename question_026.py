# Question 26: Demonstrate opening a file in append and read mode (a+)

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

f = open("sample.txt", "a+")
print("Mode:", f.mode)
f.write("Added using a+ mode.\n")
f.seek(0)
print(f.read())
f.close()
