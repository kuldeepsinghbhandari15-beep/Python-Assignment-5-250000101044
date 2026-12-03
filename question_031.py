# Question 31: Count the number of vowels in a text file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as f:
    text = f.read()
vowels = sum(1 for ch in text if ch.lower() in "aeiou")
print("Number of vowels:", vowels)
