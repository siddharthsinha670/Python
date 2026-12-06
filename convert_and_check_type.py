# Create variables containing an integer, float, and numeric string. Convert them using int(), float(), and str(). Print every converted value and its type using type().

# a = 4
# b = 5.5
# c = "5"

a = input("Enter the number :")
b = input("Enter the number :")
c = input("ENter the number :")

a_conv = int(a)
b_conv = float(b)
c_conv = str(c)

print(a_conv , type(a_conv))
print(b_conv , type(b_conv))
print(c_conv , type(c_conv))