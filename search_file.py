# wap to python to search for a particular word ina file

file = open("student.txt","r")
data = file.read()
print("File read sucessfully")

word = input("Enter the word :")
if word in data:
    print("Word Found")
else:
    print("Word Not Found")  

# print(word)
file.close()

