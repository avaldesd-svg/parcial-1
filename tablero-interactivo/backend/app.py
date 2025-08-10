import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

# Cargar variables del .env
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "tablero")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "ADMIN")

# Función para conectar a PostgreSQL
def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        cursor_factory=RealDictCursor
    )

app = Flask(__name__, static_folder='../frontend', static_url_path='/')
CORS(app)

# 📌 Ruta principal (Frontend)
@app.route('/')
def index():
    return app.send_static_file('index.html')

# 📌 Ruta API para traer retos
@app.route('/api/retos', methods=['GET'])
def get_retos():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM retos ORDER BY id ASC;")
        retos = cur.fetchall()
        cur.close()
        conn.close()
        return {"status": "success", "data": retos}
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)

