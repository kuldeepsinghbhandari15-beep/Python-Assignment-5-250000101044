# Question 30: Demonstrate close() and check whether a file is closed

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

f = open("sample.txt", "r")
print("Closed before close()?", f.closed)
f.close()
print("Closed after close()?", f.closed)
