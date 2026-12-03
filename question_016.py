# Question 16: Demonstrate the difference between write mode and append mode

with open("demo.txt", "w") as f:
    f.write("First content\n")

with open("demo.txt", "a") as f:
    f.write("Appended content\n")
print("After append mode:")
print(open("demo.txt").read())

with open("demo.txt", "w") as f:
    f.write("Overwritten content\n")
print("After write mode (old data erased):")
print(open("demo.txt").read())
