import mysql_connector 

db = mysql_connector.get_connector("player_db")
cursor = db.cursor()

sql = "insert into player(Name , Age , Jercy_No ,city) values (%s ,%s ,%s,%s)"

val = ("virat",35,18,"Delhi") 

cursor.execute(sql,val)
db.commit()

print(cursor.rowcount,"record inserted !")

cursor.close()
db.close()
