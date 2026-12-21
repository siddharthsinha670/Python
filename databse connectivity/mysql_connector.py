import mysql.connector


def get_connector(db_name=None):
    if db_name:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="sid@980680",
            database=db_name
        )
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sid@980680"
    )

print("sucessfully connected")    