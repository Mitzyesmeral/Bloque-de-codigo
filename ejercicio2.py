import mysql.connector

# Conexión limpia para XAMPP (sin contraseña)
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""  # Se deja vacío en XAMPP
)

cursor = conexion.cursor()

# Creamos y seleccionamos la base de datos
cursor.execute("CREATE DATABASE IF NOT EXISTS escuela_db")
cursor.execute("USE escuela_db")

# Creamos la tabla
consulta_crear_tabla = """
CREATE TABLE IF NOT EXISTS alumnos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    edad INT,
    carrera VARCHAR(50)
)
"""
cursor.execute(consulta_crear_tabla)

# Insertamos
consulta_insertar = "INSERT INTO alumnos (nombre, edad, carrera) VALUES (%s, %s, %s)"
datos_alumno = ("Karime Cruz", 24, "Programación")

cursor.execute(consulta_insertar, datos_alumno)

conexion.commit()
print("¡Insertado con éxito en XAMPP!")

cursor.close()
conexion.close()