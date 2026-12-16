import re
password = str(input("Enter the password :"))

pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[@#%^&+=!]).{8,}$"
if re.fullmatch(pattern,password):
    print("valid password")

else:
    print("Invalid Password")