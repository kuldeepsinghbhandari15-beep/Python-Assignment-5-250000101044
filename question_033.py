# Question 33: Count digits and special characters in a text file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as f:
    text = f.read()
digits = sum(1 for ch in text if ch.isdigit())
special = sum(1 for ch in text if not ch.isalnum() and not ch.isspace())
print("Digits:", digits)
print("Special characters:", special)
