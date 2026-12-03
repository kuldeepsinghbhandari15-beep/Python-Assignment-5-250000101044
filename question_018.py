# Question 18: Write student details (name, roll number, marks) into a file

students = [("Aarav", 1, 85), ("Bhavna", 2, 92), ("Chirag", 3, 78)]
with open("student_details.txt", "w") as f:
    for name, roll, marks in students:
        f.write(f"Name: {name}, Roll No: {roll}, Marks: {marks}\n")
print(open("student_details.txt").read())
