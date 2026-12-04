a = int(input("Enter the number:"))
b = int(input("Enter the number:"))
gcd = 1

for i in range(1, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        gcd = i

print(gcd) 

# wap to generate fabinocissi series
# wap to print factors of a given number
# write a list finction that takes a stirng input and cheack if its palindome or not .