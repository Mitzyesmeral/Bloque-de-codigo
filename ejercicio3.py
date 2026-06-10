import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Daniel3412",
    database="escuela_db"
)

cursor = conexion.cursor()
consulta_actualiar = "UPDATE alumnos SET edad = %s WHERE nombre = %s"
datos_nuevos = (21, "Leiva Olgin")
cursor.execute(consulta_actualiar, datos_nuevos)
conexion.commit()

if cursor.rowcount > 0:
    print(f"¡Éxito! Se actualizó el registro de {datos_nuevos[1]}.")
else:
    print("No se encontró el alumno para actualizar.")
    
cursor.close()
conexion.close()