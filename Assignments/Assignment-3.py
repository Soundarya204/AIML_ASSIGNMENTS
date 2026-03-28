#Assignment for (12/02/2026)
#Assignment Name: Smart Input Program

#Question:Build a Python program that takes name, age, hobby and prints a personalized message.


#Description:This program uses input and conditions to categorize age.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior"

print(f"Hello {name}! You are a {category} and you like {hobby}.")
