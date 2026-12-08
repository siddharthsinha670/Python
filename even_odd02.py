# 3. Even and Odd Numbers: Print even numbers and odd numbers from 1 to 50 using loops.

print("Even numbers:")
for i in range(1,51):
    if(i % 2 == 0):
        print(i,end=" ")


print("\nOdd numbers:")
for i in range(1,51):
    if( i % 2 != 0):
        print(i , end=" ")

