import re

print ("Password Strenght Checker")

password = input ("Enter a password: ")

lenght = len (password) >= 8
uppercase = re.search("[A-Z]", password)
lowercase = re.search("[a-z]", password)
number = re.search("[0-9]", password)
special = re.search("[!@#$%^&*(),.?\":{}|<>]", password)

score = sum ([lenght, bool(uppercase), bool(lowercase), bool(number), bool(special)])

if score == 5:
    print ("Strong password")
elif score >= 3:
     print("Moderate password")
else:
    print ("Weak password")
