import mysql.connector

connection = mysql.connector.connect( host="localhost",user="root",passwd="root",database="world")
cursor = connection.cursor()
cursor.execute("select * from country where name= 'India'")
#print(cursor.fetchall())
columns = cursor.description
print(cursor.description)
strs=columns[0] #('Code', 254, None, None, None, None, 0, 16387, 255)
print(strs[0])

print(cursor.fetchall())
print(type(cursor.fetchall()))
