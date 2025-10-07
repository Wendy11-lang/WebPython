import mysql.connector
from mysql.connector import Error   

def create_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'lenguajedos',
        )
        print("Conexion exitosa a la base de datos")
    except Error as e:
        print(f"Error al conectar a la base de datos: {e}")
    return connection