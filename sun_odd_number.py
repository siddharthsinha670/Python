#  Sum of Odd Numbers: Take n as input and calculate the sum of odd numbers from 1 to n.


num = int(input("Enter the number :"))

total = 0
for i in range(1 , num+1):
    if(i % 2 ==1):
        total += i

print("it is an odd number.",total)        