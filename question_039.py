# Question 39: Write file contents into another file in reverse character order

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as src:
    text = src.read()
with open("reversed.txt", "w") as dst:
    dst.write(text[::-1])
print(open("reversed.txt").read())
