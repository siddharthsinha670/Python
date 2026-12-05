num = int(input("Enter the number : "))

print(f"{num} is factor:")

for i in range(1, num + 1):
    if num % i == 0:
        print(i, end=" ") 