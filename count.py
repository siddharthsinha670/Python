f = open("student.txt","r")
data = f.read()
words = data.split()
count = len(words)
print("total words",count)
f.close()


