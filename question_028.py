# Question 28: Change the file pointer position using seek()

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample.txt", "r") as f:
    f.seek(6)
    print("Position:", f.tell())
    print("Read from position 6:", f.read(5))
    f.seek(0)
    print("Back at start:", f.read(5))
