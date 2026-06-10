import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="tu_password",
    database="escuela_db"
)

cursor = conexion.cursor()
consulta_borrar = "DELETE FROM alumnos WHERE nombre = %s"

alumno_a_eliminar = ("Melanie",)

cursor.execute(consulta_borrar, alumno_a_eliminar)

conexion.commit()

if cursor.rowcount > 0:
    print(f"Alumno {alumno_a_eliminar[0]} eliminado con éxito.")
else:
    print("No se encontró ningún alumno con ese nombre.")

cursor.close()
conexion.close()