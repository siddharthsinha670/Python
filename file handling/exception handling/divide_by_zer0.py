# 1. wap to handle division by 0 using exception handling

try:
    firstNum = int(input("Enter the first number :"))
    secondNum = int(input("ENter the second number :"))
    
    result = firstNum / secondNum
    print("Result = ", result)

except ZeroDivisionError:
    print("Cannot dividible by 0")
finally:
    print("Yor can also try another value ........")
