import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password ="sid@980680"
)

cur = conn.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS football_db")
cur.execute("USE football_db")

print("Database created sucessfully !")
cur.close()
conn.close()