# Tablero Interactivo - Proyecto (Flask + PostgreSQL + Frontend estático)

Estructura creada: backend (Flask) + frontend (HTML/CSS/JS) + db scripts.

Instrucciones rápidas:
1. Crea la base de datos `tablero` en pgAdmin (o usando psql).
2. Desde pgAdmin, abra el archivo `db/init.sql` y ejecútalo sobre la BD `tablero` para crear la tabla y datos de ejemplo.
3. En la carpeta `backend/` están los archivos y el `.env` con la contraseña `ADMIN` por defecto.
4. Crea un entorno virtual, instala dependencias: `pip install -r backend/requirements.txt`
5. Ejecuta el backend: `python backend/app.py`
6. Abre en tu navegador: `http://localhost:5000`

Nota: el proyecto está hecho sin Node.js, usando Flask y fetch en el frontend.
