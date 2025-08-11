import mysql.connector

database = mysql.connector.connect(
    
    user = 'root',
    password='Eswar@12345',
    host= 'localhost'
)
cursor =database.cursor()
cursor.execute("CREATE DATABASE eswar")
print('All Done')
