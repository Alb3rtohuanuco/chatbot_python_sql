import pyodbc
import os
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

server = os.getenv("DB_SERVER")
database = os.getenv("DB_NAME")
username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
driver = os.getenv("DB_DRIVER")

try:
    # Crear conexión
    connection = pyodbc.connect(
        f'DRIVER={{{driver}}};'
        f'SERVER={server};'
        f'DATABASE={database};'
        f'UID={username};'
        f'PWD={password}'
    )
    print("✅ Conexión exitosa a SQL Server")

    # Crear cursor y ejecutar una consulta simple
    cursor = connection.cursor()
    cursor.execute("SELECT @@VERSION;")
    row = cursor.fetchone()
    print("Versión de SQL Server:", row[0])

    # Cerrar conexión
    connection.close()

except Exception as e:
    print("❌ Error al conectar:", e)
