import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "sid@980680"
)

if conn.is_connected():
    print("MYSQL is sucessfully connected !")

con = conn.cursor()    

con.execute("""CREATE DATABASE IF NOT EXISTS cricket_db""") 
print("Database sucessfully executed.") 
con.execute("USE cricket_db")

con.execute("""
    CREATE TABLE IF NOT EXISTS cricket(
    cricket_id int primary key auto_increment,
    name varchar(50) not null,
    country varchar(50),
    position int not null,
    score int )
""")
print("Table created sucessfully.")

cricket_id = int(input("Enter the jercy number : "))
name = input("Enter the name of the player: ")
country = input("Enter the counrty you have played for: ")
position = int(input("Enter the postion you are playing the : "))
score = int(input("Enter the score you have scored in the last match : "))

sql = "INSERT INTO cricket(cricket_id, name, country , position , score) value (%s,%s,%s,%s,%s)"
con.execute(sql,(cricket_id,name,country,position,score))

conn.commit()

print("Data inserted sucessfully")



con.close()
conn.close()
    