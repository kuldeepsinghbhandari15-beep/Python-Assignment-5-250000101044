# Question 25: Demonstrate opening a file in write and read mode (w+)

f = open("wplus.txt", "w+")
print("Mode:", f.mode)
f.write("Hello from w+ mode\n")
f.seek(0)
print(f.read())
f.close()
