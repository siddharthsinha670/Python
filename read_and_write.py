file = open("student.txt","w+")
data = file.read()
data = file.write("\n Course : BCA")

print("file read and write sucessfully")
file.close()