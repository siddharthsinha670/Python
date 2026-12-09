# 8. Print Numbers in a Given Range: Take start and end values and print all numbers between them.

start = int(input("Enter the start number: "))
end = int(input("Enter the end number: "))

for i in range(start, end+1):
    print(i)