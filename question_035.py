# Question 35: Search for a specific word in a file and display whether it exists

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

word = "Python"
with open("sample.txt", "r") as f:
    text = f.read()
if word in text:
    print(f"'{word}' exists in the file.")
else:
    print(f"'{word}' does not exist in the file.")
