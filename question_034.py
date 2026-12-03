# Question 34: Count the occurrences of a particular word in a text file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

word = "python"
with open("sample.txt", "r") as f:
    words = f.read().lower().split()
print(f"'{word}' occurs", words.count(word), "time(s)")
