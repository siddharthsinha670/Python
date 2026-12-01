firstNum = int(input("Enter the first number :"))
secondNum = int(input("Enter the secoond number :"))
thirdNum = int(input("Enter the third number :"))

if(firstNum > secondNum) and (firstNum > thirdNum):
    print("first number is greater.",firstNum)

elif(secondNum > thirdNum) and (secondNum > firstNum):
    print("second number is greater.",secondNum)

elif(thirdNum > firstNum) and (thirdNum > secondNum):
    print("THird number is greater.",thirdNum)

else:
    print("the number is equal")

      