# 10. Sum of Even Numbers: Take n as input and calculate the sum of even numbers from 1 to n.

num = int(input("Enter the number:"))

for i in range(num):
    if(num % 2 == 0):
        num+= 1
        print("sum of the number",i)