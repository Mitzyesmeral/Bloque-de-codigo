import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="tu_password",
    database="escuela_db"
)

cursor = conexion.cursor()

consulta_filtrar = "SELECT * FROM alumnos WHERE edad > %s"
edad_limite = (18,)

cursor.execute(consulta_filtrar, edad_limite)

resultados = cursor.fetchall()

print("--- Alumnos mayores de 18 años ---")
for fila in resultados:
    print(fila)

cursor.close()
conexion.close()