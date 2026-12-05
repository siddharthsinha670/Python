#  Take two values from the user. Convert them into suitable numeric types and display addition, subtraction, multiplication, division, and floor division. Print the type of each result.

valueOne = int(input("Enter the first value :"))
valueTwo = int(input("Enter the second value :"))

add = int(valueOne + valueTwo)
sub = int(valueOne - valueTwo)
multiply = float(valueOne * valueTwo)

if valueTwo != 0:
    divide = float(valueOne / valueTwo)
    print("Divide",divide)
else:
    print("Enter the another value at valueTwo")    
    
print("Add",add)
print("Substract",sub)
print("Multiply",multiply)