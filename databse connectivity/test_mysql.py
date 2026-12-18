import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="sid@980680"  # yahan apna MySQL password dalein
    )

    if conn.is_connected():
        print("MySQL se connection successful ho gaya!")
        print("MySQL Server version:", conn.server_info)
        conn.close()

except mysql.connector.Error as err:
    print("Error aaya:", err)