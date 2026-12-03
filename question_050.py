# Question 50: Create a file, write data, read it, close it and delete it

import os

f = open("temp.txt", "w")
f.write("Temporary data\nSecond line\n")
f.close()
print("File created and data written.")

f = open("temp.txt", "r")
print("Contents:")
print(f.read())
f.close()
print("File closed:", f.closed)

os.remove("temp.txt")
print("File deleted. Exists?", os.path.exists("temp.txt"))
