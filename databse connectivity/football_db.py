import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sid@980680"
)

cur = conn.cursor()

# Naya database create karne ke liye
cur.execute("CREATE DATABASE IF NOT EXISTS football_db")
cur.execute("USE football_db")

print("Database created successfully!")
cur.close()
conn.close()