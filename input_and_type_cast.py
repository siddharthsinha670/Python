#  Take the user's name and age as input. Keep the name as a string, convert age into an integer, and print the age after 5 years. Display the type of each variable.

userName =  input("Enter the name of the user :")
userAge =  input("Enter the age of the user :")

userName_conv = str(userName)
userAge_conv = int(userAge) + 5

print(userName_conv , type(userName_conv))
print(userAge_conv , type(userAge_conv))

