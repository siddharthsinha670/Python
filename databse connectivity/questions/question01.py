import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sid@980680"
)

if conn.is_connected():
    print("My sql is sucessfully connected !")

con = conn.cursor()
con.execute("CREATE DATABASE IF NOT EXISTS python_db")
print("Database sucessfully executed !")
con.execute("USE python_db")

con.execute("""
    CREATE TABLE IF NOT EXISTS students(
    student_id int primary key auto_increment,
    name varchar(100) not null,
    age int,
    course varchar(50),
    marks decimal(5,2))
    """)

print("Table sucessfully executed !")

sql = "insert into students(name,age,course,marks) values(%s,%s,%s,%s)"
val = ("siddharth sinha",20 , "bca",471)
val = ("Rohit sharma",40, ",mca","264")
val = ("virat kholi",30,"b-tech",181)
val = ("Gautam Ghambhir","89","ba","91")

con.execute(sql,val)
conn.commit()

print("data sucessfully inserted .")



con.close()
conn.close()