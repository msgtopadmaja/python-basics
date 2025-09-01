# while - it is a statement that will execute it's blocks of code, as long as it's condition remains true

name = ""

while len(name) == 0:
    name = input("Enter your name")

print("Hello,", name)