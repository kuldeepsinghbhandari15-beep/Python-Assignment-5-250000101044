# Question 12: Write five student names into a text file

students = ["Aarav", "Bhavna", "Chirag", "Divya", "Esha"]
with open("students.txt", "w") as f:
    for name in students:
        f.write(name + "\n")
print("Five student names written.")
