import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="tu_password"
)

cursor = conexion.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS escuela_db")
print("Éxito")

cursor.close()
conexion.close()