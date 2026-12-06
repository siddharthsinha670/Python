#  Take a string from the user and convert it into a Boolean value. Test an empty input and a non-empty input. Print the Boolean result and explain why the text "False" evaluates to True.

name = int(input("Enter the string :"))

name_boolean = bool(name)
name_boolean1 = type(name)

print(name_boolean)
print(name_boolean1) 