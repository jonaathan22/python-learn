name = input("Enter your name: ")
if len(name) < 5:
    print("Your name is longer than 5 characters.")
elif len(name) > 50:
    print("Your name is shorter than 50 characters.")
else:
    print(f"{name} has been taken")