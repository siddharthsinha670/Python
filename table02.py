#  Multiplication Table: Take a number as input and print its table from 1 to 10.
num =  int(input("Enter the given number: "))

print(f"\ntable of {num}")
for a in range(1,11):
    print(f"{num} x {a} = {num*a}")