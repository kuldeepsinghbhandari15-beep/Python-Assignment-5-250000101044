# Question 22: Demonstrate opening a file in write mode (w)

f = open("write_demo.txt", "w")
print("Mode:", f.mode)
f.write("Written in 'w' mode (creates file / erases old content).\n")
f.close()
print(open("write_demo.txt").read())
