# #if statement
# age = int(input("What is your age?"))
# if age >= 18:
#     print("You are old enough to vote")
# elif age <=0:
#     print("Check your input value")
# else:
#     print("You are not old enough to vote")

# Logical operator (and,or,not) - used to check if two or more conditional statement
temp = int(input("Enter the temperature"))

# if temp >= 0 and temp <= 30:
#     print("The temperature is good today", temp)
# elif temp < 0 and temp > 30:
#     print("The temperature is bad today", temp)

if not(temp >= 0 and temp <= 30):
    print("The temperature is good today", temp)
elif not(temp < 0 or temp > 30):
    print("The temperature is bad today", temp)
