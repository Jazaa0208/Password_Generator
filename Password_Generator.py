import random as re 
print("=============================")
print("Welcome to password Generator")
print("=============================")

length = int(input("Enter the length of the password you want : "))

uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
special = "!@#$%^&*"

password  = []

password.append(re.choice(uppercase))
password.append(re.choice(lowercase))
password.append(re.choice(numbers))
password.append(re.choice(special))

all_char = uppercase+lowercase+numbers+special

for i in range(length - 4):
    password.append(re.choice(all_char))

re.shuffle(password)


final_password = ''.join(password)


print("Generated Password:", final_password)