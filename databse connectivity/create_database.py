import mysql_connector

db = mysql_connector.get_connector()
cursor = db.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS player_db")
cursor.execute("USE player_db")

cursor.execute("""
CREATE TABLE IF NOT EXISTS PLAYER (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    NAME VARCHAR(40),
    AGE INT,
    JERCY_NO VARCHAR(30),
    CITY VARCHAR(30)
)
""")

print("Database and table created successfully!")
cursor.close()
db.close() 
