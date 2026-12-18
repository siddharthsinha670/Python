# File Information: Open a file and display its name, mode, and closed status using the appropriate file object attributes.

file = open("student.txt","r")

mode = file.mode
print(mode)

name = file.name
print(name)

file.close()