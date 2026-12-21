import mysql_connector

conn = mysql_connector.get_connector("college")
cursor = conn.cursor()
cursor.execute("SELECT * FROM student")

for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()