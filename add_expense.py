#codigo para agregar gastos

import os
import pyodbc
from dotenv import load_dotenv
from datetime import datetime

# 1. Cargar variables desde .env
load_dotenv()

server = os.getenv("DB_SERVER")
database = os.getenv("DB_NAME")
username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
driver = os.getenv("DB_DRIVER")

# 2. Construir cadena de conexión
conn_str = f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};UID={username};PWD={password}"

try:
    # 3. Conectar
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    print("✅ Conexión exitosa a la base de datos")

    # 4. Pedir teléfono para identificar usuario
    telefono = input("Ingrese su número de teléfono: ").strip()
    cursor.execute("SELECT Id FROM Usuarios WHERE Telefono = ?", (telefono,))
    row = cursor.fetchone()
    if not row:
        raise Exception("Usuario no encontrado. Primero registre el usuario.")
    usuario_id = row[0]

    # 5. Pedir datos del gasto
    monto = float(input("Ingrese el monto del gasto: "))
    categoria_nombre = input("Ingrese la categoría: ").strip()
    descripcion = input("Ingrese una descripción: ").strip()
    fecha = input("Ingrese la fecha (YYYY-MM-DD) o deje vacío para usar hoy: ").strip()
    if fecha == "":
        fecha = datetime.today().strftime("%Y-%m-%d")

    # 6. Buscar categoría o crearla
    cursor.execute("SELECT Id FROM Categorias WHERE UsuarioId = ? AND Nombre = ?", (usuario_id, categoria_nombre))
    row = cursor.fetchone()
    if row:
        categoria_id = row[0]
    else:
        cursor.execute("INSERT INTO Categorias (UsuarioId, Nombre) VALUES (?, ?)", (usuario_id, categoria_nombre))
        conn.commit()
        cursor.execute("SELECT @@IDENTITY")  # Obtener último ID insertado
        categoria_id = cursor.fetchone()[0]

    # 7. Insertar en la tabla Transacciones
    sql = """
        INSERT INTO Transacciones (UsuarioId, Tipo, Monto, CategoriaId, Descripcion, Fecha)
        VALUES (?, 'GASTO', ?, ?, ?, ?)
    """
    cursor.execute(sql, (usuario_id, monto, categoria_id, descripcion, fecha))
    conn.commit()

    print("💾 Gasto registrado correctamente")

except Exception as e:
    print("❌ Error:", e)

finally:
    if 'conn' in locals():
        conn.close()






