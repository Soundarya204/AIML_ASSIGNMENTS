#Assignment for - 7th Feb 2026

#Question:Create a strong code for password authentication using python

#Description:#Write a program to check whether a password is strong using conditions like length, uppercase, lowercase, digits, and special characters.


import re

def check_password(password):
    if len(password) < 8:
        return "Weak Password"
    if not re.search("[A-Z]", password):
        return "Weak Password"
    if not re.search("[a-z]", password):
        return "Weak Password"
    if not re.search("[0-9]", password):
        return "Weak Password"
    if not re.search("[@#$%^&*]", password):
        return "Weak Password"
    return "Strong Password"

password = input("Enter password: ")
print(check_password(password))