# 5. Sum of First N Numbers: Take n as input and calculate the sum from 1 to n.

num = int(input("Enter the number: "))

total = 1
for i in range(1, num + 1):
    total += i

print("Sum =", total)


