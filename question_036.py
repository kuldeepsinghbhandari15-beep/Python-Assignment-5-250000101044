# Question 36: Find the longest word in a text file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as f:
    words = f.read().split()
longest = max(words, key=len)
print("Longest word:", longest, "(length", len(longest), ")")
