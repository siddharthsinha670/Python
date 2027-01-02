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

con.close()
conn.close()  