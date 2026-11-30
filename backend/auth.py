from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from db import pool, get_conn
from werkzeug.security import generate_password_hash,check_password_hash

auth = Blueprint("auth",__name__)

@auth.post("/api/login")
def login():

    data = request.json
    conn = get_conn()
    cursor = conn.cursor(dictionary=True) 

    if not data:
        return jsonify({"error": "json body required"}), 400
    
    if "username" not in data:
        return jsonify({"error": "username required"}), 400

    if "password" not in data:
        return jsonify({"error": "password required"}), 400


    sql_query = "SELECT user_id, password_hash FROM users WHERE username = %s"

    try:
        
        cursor.execute(sql_query,(
            data['username'],
        )
        )

        enrolled_user = cursor.fetchone()

        if not enrolled_user:
            return jsonify({"error":"Invailed credentials"})

        if not check_password_hash(
            enrolled_user["password_hash"],
            data["password"]
        ):
            return jsonify({"error":"Invailed credentials"})
        
        token = create_access_token(identity=str(enrolled_user["user_id"]))
        
        return jsonify({"access_token":token})


    finally:
        cursor.close()
        conn.close()


@auth.post("/api/register")
def register():

    data = request.json
    conn = get_conn()
    cursor = conn.cursor(dictionary=True) 

    if not data:
        return jsonify({"error": "json body required"}), 400
    
    if "username" not in data:
        return jsonify({"error": "username required"}), 400

    if "password" not in data:
        return jsonify({"error": "password required"}), 400

    password_hash = generate_password_hash(data['password'])
    
    sql_query = "INSERT INTO users (username,password_hash) VALUES (%s,%s)"

    try:

        cursor.execute(sql_query,(
            data['username'],
            password_hash
        )
        )

        conn.commit()

        return jsonify({"message": "added user"})

    finally:
        cursor.close()
        conn.close()


@auth.delete("/api/usr_delete")
@jwt_required()
def usr_delete():

    user_id = get_jwt_identity()
    data = request.json
    conn = get_conn()
    cursor = conn.cursor(dictionary=True) 

    if not data:
        return jsonify({"error": "json body required"}), 400
    
    if "username" not in data:
        return jsonify({"error": "username required"}), 400

    if "password" not in data:
        return jsonify({"error": "password required"}), 400
    
    sql_query = "SELECT username,password_hash FROM users WHERE user_id = %s"

    try:

        cursor.execute(sql_query,(
            user_id,
        )
        )

        user = cursor.fetchone()
        
        if not data["username"] == user["username"]:
            return jsonify({"error":"Invailed Input Data"})        
        elif not check_password_hash(
            user["password_hash"],
            data["password"]
        ):
            return jsonify({"error":"Invailed credentials"})
        
        sql_query = "DELETE FROM users WHERE user_id = %s"
    
        cursor.execute(sql_query,(
            user_id,
        )
        )
    
        conn.commit()

        return jsonify({"message":"Deleted user info"})

    finally:
        cursor.close()
        conn.close()