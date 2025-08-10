from flask import Blueprint, request, jsonify
from db import get_conn
from psycopg2.extras import RealDictCursor

api_bp = Blueprint('api_bp', __name__)

@api_bp.route('/retos', methods=['GET'])
def list_retos():
    categoria = request.args.get('categoria')
    dificultad = request.args.get('dificultad')
    q = "SELECT * FROM retos"
    params = []
    if categoria and dificultad:
        q += " WHERE categoria = %s AND dificultad = %s"
        params = [categoria, dificultad]
    elif categoria:
        q += " WHERE categoria = %s"
        params = [categoria]
    elif dificultad:
        q += " WHERE dificultad = %s"
        params = [dificultad]
    q += " ORDER BY id ASC"
    try:
        conn = get_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(q, params)
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify(rows)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/retos', methods=['POST'])
def create_reto():
    data = request.get_json()
    required = ['titulo','descripcion','categoria','dificultad','estado']
    if not data or not all(k in data for k in required):
        return jsonify({'error':'faltan campos'}),400
    try:
        conn = get_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute(
            'INSERT INTO retos (titulo, descripcion, categoria, dificultad, estado) VALUES (%s,%s,%s,%s,%s) RETURNING *',
            (data['titulo'],data['descripcion'],data['categoria'],data['dificultad'],data['estado'])
        )
        new = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return jsonify(new), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/retos/<int:rid>', methods=['GET'])
def get_reto(rid):
    try:
        conn = get_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('SELECT * FROM retos WHERE id = %s', (rid,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if not row:
            return jsonify({'error':'no encontrado'}), 404
        return jsonify(row)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/retos/<int:rid>', methods=['PATCH'])
def update_estado(rid):
    data = request.get_json()
    if not data or 'estado' not in data:
        return jsonify({'error':'estado requerido'}),400
    try:
        conn = get_conn()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('UPDATE retos SET estado = %s WHERE id = %s RETURNING *', (data['estado'], rid))
        updated = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        if not updated:
            return jsonify({'error':'no encontrado'}),404
        return jsonify(updated)
    except Exception as e:
        return jsonify({'error': str(e)}),500

@api_bp.route('/retos/<int:rid>', methods=['DELETE'])
def delete_reto(rid):
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute('DELETE FROM retos WHERE id=%s', (rid,))
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'message':'eliminado'}),200
    except Exception as e:
        return jsonify({'error': str(e)}),500
