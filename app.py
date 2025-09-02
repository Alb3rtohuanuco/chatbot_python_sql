import os
import pyodbc
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)

# Conexión con SQL Server
def get_connection():
    conn = pyodbc.connect(
        f"DRIVER={{{os.getenv('DB_DRIVER')}}};"
        f"SERVER={os.getenv('DB_SERVER')};"
        f"DATABASE={os.getenv('DB_DATABASE')};"
        f"UID={os.getenv('DB_USER')};"
        f"PWD={os.getenv('DB_PASSWORD')}"
    )
    return conn

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    msg = request.form.get("Body").lower()
    resp = MessagingResponse()
    conn = get_connection()
    cursor = conn.cursor()

    if msg.startswith("gaste"):
        try:
            parts = msg.split()
            monto = float(parts[1])
            categoria = parts[3] if len(parts) > 3 else "General"

            cursor.execute("INSERT INTO Transacciones (tipo, categoria, monto) VALUES (?, ?, ?)",
                           ("Gasto", categoria, monto))
            conn.commit()

            resp.message(f"✔ Gasto registrado: {categoria} - {monto}")
        except:
            resp.message("⚠ Formato inválido. Ejemplo: 'Gaste 20 en comida'")

    elif msg.startswith("ingrese"):
        try:
            parts = msg.split()
            monto = float(parts[1])
            categoria = parts[3] if len(parts) > 3 else "General"

            cursor.execute("INSERT INTO Transacciones (tipo, categoria, monto) VALUES (?, ?, ?)",
                           ("Ingreso", categoria, monto))
            conn.commit()

            resp.message(f"💰 Ingreso registrado: {categoria} - {monto}")
        except:
            resp.message("⚠ Formato inválido. Ejemplo: 'Ingrese 100 por sueldo'")

    elif msg == "resumen":
        cursor.execute("SELECT tipo, categoria, monto, fecha FROM Transacciones ORDER BY fecha DESC")
        rows = cursor.fetchall()
        if not rows:
            resp.message("📊 No hay transacciones registradas todavía.")
        else:
            texto = "📊 Últimas transacciones:\n"
            for r in rows[:5]:  # solo mostrar 5 últimas
                texto += f"- {r.tipo}: {r.categoria} {r.monto} ({r.fecha})\n"
            resp.message(texto)

    else:
        resp.message("👋 Hola! Puedes escribir:\n"
                     "- 'Gaste 50 en comida'\n"
                     "- 'Ingrese 100 por sueldo'\n"
                     "- 'Resumen' para ver tus movimientos")

    conn.close()
    return str(resp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
