import os
import pyodbc
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def get_connection():
    try:
        conn = pyodbc.connect(
            f"DRIVER={{{os.getenv('DB_DRIVER')}}};"
            f"SERVER={os.getenv('DB_SERVER')};"
            f"DATABASE={os.getenv('DB_DATABASE')};"
            f"UID={os.getenv('DB_USER')};"
            f"PWD={os.getenv('DB_PASSWORD')}"
        )
        print("✅ Conexión a SQL Server exitosa.")
        return conn
    except Exception as e:
        print("❌ Error al conectar a SQL Server:", e)
        return None
