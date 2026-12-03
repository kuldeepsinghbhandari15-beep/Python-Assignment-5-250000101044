# Question 13: Write multiple lines using writelines()

lines = ["Line one\n", "Line two\n", "Line three\n"]
with open("lines.txt", "w") as f:
    f.writelines(lines)
with open("lines.txt") as f:
    print(f.read())
