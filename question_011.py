# Question 11: Create a new text file and write a welcome message into it

with open("welcome.txt", "w") as f:
    f.write("Welcome to Python File Handling!\n")
print("File created.")
with open("welcome.txt") as f:
    print(f.read())
