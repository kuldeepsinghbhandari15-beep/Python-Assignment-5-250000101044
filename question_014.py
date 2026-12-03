# Question 14: Accept text from the user and store it in a file

text = input("Enter some text: ")
with open("user_text.txt", "w") as f:
    f.write(text + "\n")
print("Text saved to user_text.txt")
