# Create and Write a File: Open a file named student.txt in write mode. Write your name, class, and city on separate lines. Close the file and display a success message.

file = open("student.txt","w")
print("file created sucessfully")

file.write("Name : Siddharth Sinha")
file.write( "\n sem : 5th") 
file.write("\n city : Muzaffarpur")
print("inserted into the file")

file.close()

# Read a File: Open student.txt in read mode and display its complete content using read().

file = open("student.txt","r")
data = file.read()
print("file read sucessfully")
print(data)
file.close()

# Read One Line: Create a file containing at least three lines. Read and display only the first line using readline().

print("data read line by line")
file = open("student.txt","r")
data = file.readline()
print(data)
file.close()

# Read All Lines: Create a text file with five lines. Use readlines() and display the returned list and the total number of lines.

print("read lines and count the total number of lines")
file = open("student.txt","r")
data = file.readlines()
print(data)
count = len(data)
print("The total number of count of the line is :",count)

file.close()

# Append New Content: Open student.txt in append mode and add your course and favourite programming language without deleting the previous content.

file = open("student.txt","a")
file.write("\n Programming language : python")
print("Sucessfully appended")
print(data)
file.close()