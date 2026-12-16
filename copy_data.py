# wap in python to copy data from one file to another.
f1 = open("student.txt","r")
data = f1.read()
print("file read sucessfully")
print("data :",data)
f1.close()

f2 = open("copy.txt","w")
print("file created sucessfully")
data = f2.write(data)
print("data copied sucessfully")

f2.close