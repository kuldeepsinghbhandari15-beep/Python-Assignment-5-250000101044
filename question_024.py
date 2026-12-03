# Question 24: Demonstrate opening a file in read and write mode (r+)

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

f = open("sample.txt", "r+")
print("Mode:", f.mode)
print("Reading:", f.read())
f.write("Written using r+ mode.\n")
f.seek(0)
print("After writing:")
print(f.read())
f.close()
