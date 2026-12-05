# input without casting vs with casting
# Take two numbers as input. First display the result of joining them with + without conversion. Then convert them into integers and display their arithmetic sum. Explain the difference in code comments.

valueOne = (input("Enter  the first number:"))  
valueTwo = (input("Enter  the second number:"))

print(valueOne + valueTwo)

valueOne = int(valueOne)
valueTwo = int(valueTwo)

print(valueOne + valueTwo)
