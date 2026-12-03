# Question 20: Store the first 100 natural numbers in a text file

with open("numbers.txt", "w") as f:
    for i in range(1, 101):
        f.write(str(i) + "\n")
print("First 100 natural numbers written to numbers.txt")
