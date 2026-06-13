from flask import request, jsonify
from config.database import get_connection
from utils.reponse import api_response
import bcrypt

def register():

    data = request.get_json()

    nombre = data["nombre"]
    correo = data["correo"]
    password = data["password"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE correo=%s",
        (correo,)
    )

    usuario = cursor.fetchone()

    if usuario:
        return jsonify(
            api_response(
                False,
                "Correo ya registrado",
                None,
                "DUPLICATE_EMAIL"
            )
        ), 400

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    cursor.execute(
        """
        INSERT INTO usuarios
        (nombre, correo, password)
        VALUES (%s,%s,%s)
        RETURNING id
        """,
        (
            nombre,
            correo,
            password_hash.decode("utf-8")
        )
    )

    nuevo_id = cursor.fetchone()[0]

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify(
        api_response(
            True,
            "Usuario registrado",
            {
                "id": nuevo_id,
                "nombre": nombre,
                "correo": correo
            }
        )
    ), 201
def login():

    data = request.get_json()

    correo = data["correo"]
    password = data["password"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE correo=%s",
        (correo,)
    )

    usuario = cursor.fetchone()

    cursor.close()
    conn.close()

    if not usuario:
        return jsonify(
            api_response(
                False,
                "Usuario no encontrado"
            )
        ), 404

    password_correcto = bcrypt.checkpw(
        password.encode("utf-8"),
        usuario[3].encode("utf-8")
    )

    if not password_correcto:
        return jsonify(
            api_response(
                False,
                "Contraseña incorrecta"
            )
        ), 401

    return jsonify(
        api_response(
            True,
            "Login exitoso",
            {
                "id": usuario[0],
                "nombre": usuario[1],
                "correo": usuario[2]
            }
        )
    )

def get_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id,nombre,correo FROM usuarios"
    )

    usuarios = cursor.fetchall()

    lista = []

    for u in usuarios:
        lista.append({
            "id": u[0],
            "nombre": u[1],
            "correo": u[2]
        })

    cursor.close()
    conn.close()

    return jsonify(
        api_response(
            True,
            "Lista usuarios",
            lista
        )
    )

def delete_user(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM usuarios WHERE id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify(
        api_response(
            True,
            "Usuario eliminado"
        )
    )