# 10. Sum of Even Numbers: Take n as input and calculate the sum of even numbers from 1 to n.

num = int(input("Enter the number: "))

total = 0
for i in range(1, num + 1):
    if i % 2 == 0:
        total += i

print("Sum of even numbers =", total)      