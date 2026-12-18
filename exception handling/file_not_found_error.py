# file not found multiple error

try:
    file = open("student.txt","r+")
    data =file.read()
    print("file read sucessfully and read")
    print(data)
    file.close()
except FileNotFoundError:
    print("file not found")
except FileExistsError:
    print("File not exists")
except AttributeError:
    print("Attribute Error occurs")    
finally:
    print("retry.......")         