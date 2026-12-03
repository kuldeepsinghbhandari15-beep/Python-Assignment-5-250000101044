# Question 9: Display only lines that contain a particular word

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

word = "Python"
with open("sample.txt", "r") as f:
    for line in f:
        if word in line:
            print(line, end="")
