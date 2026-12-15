# write a program create a method to find the largest of three number.

class number:
    def largest(self,a,b,c):
 
        if(a > b and a > c):
            return("A is largest number =",a)
        elif(b>a and b > c):
            return("B is largest number =",b)  
        elif(c > a and c > b):
            return("C is largest number =",c)
        else:
            return("You entered a invalid input") 

obj = number()

x = int(input("Enter the first number :"))
y = int(input("Enter the second number :"))
z = int(input("Enter the third number :"))
                      

# obj = number()
obj.largest
print(obj.largest(x,y,z))                