# Question 40: Merge the contents of two text files into a third file

# Setup: create a sample file so this program runs on its own
with open("sample.txt", "w") as f:
    f.write("Hello World\nPython is fun\nFile handling in Python\nWelcome to Python 123!\n")

with open("sample2.txt", "w") as f:
    f.write("This is the second file.\nIt has more text.\n")

with open("merged.txt", "w") as out:
    for name in ("sample.txt", "sample2.txt"):
        with open(name, "r") as f:
            out.write(f.read())
print(open("merged.txt").read())
