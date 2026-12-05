number = int(input("Enter the number :"))
firstNum = 0
secondnum = 1

print("Fibonacci Series")
for i in range(number):
    print(firstNum, end="")
    nextNum = firstNum + secondnum
    firstNum = secondnum
    secondnum = nextNum