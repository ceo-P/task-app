import os
from flask import Flask,request,jsonify
import json
from db import init_schema, pool, get_conn
from flask_cors import CORS
from flask_jwt_extended import JWTManager, jwt_required, get_jwt_identity
from auth import auth

app = Flask(__name__)
CORS(app)

app.config["JWT_SECRET_KEY"] = os.getenv('JWT_SECRET_KEY') 
jwt = JWTManager(app)

app.register_blueprint(auth)


@app.get("/api/health")
def health():
    return {"status": "ok"}, 200


@app.get('/api/tasks')
@jwt_required()
def task():

    user_id = get_jwt_identity()
    status = request.args.get("status")
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)
    param = [user_id]

    try:

        sql_query = "SELECT id, title, status FROM tasks WHERE user_id = %s"
        
        if status is not None:
            sql_query += " AND status = %s"
            param.append(status)
        
        cursor.execute(sql_query,param)

        result = cursor.fetchall()
        return jsonify(result)
    
    finally:
        cursor.close()
        conn.close()

@app.post('/api/tasks')
@jwt_required()
def add_task():

    user_id = get_jwt_identity()
    conn = get_conn()
    cursor = conn.cursor(dictionary=True) 
    data=request.json
    allowed_status = ["undone", "in_progress", "done"]

    if not data:
        return jsonify({"error": "json body required"}), 400
    
    if "status" not in data:
        return jsonify({"error": "status required"}), 400

    if data['status'] not in allowed_status:
        return jsonify({"error": "status invailed"}), 400


    try:

        sql_query = "INSERT INTO tasks (user_id,title,status) VALUES (%s,%s,%s)"

        cursor.execute(sql_query,(
            user_id,
            data['task'],
            data['status']
        )
        )
    
        conn.commit()
        return jsonify({"message": "added"})
    
    finally:
        cursor.close()
        conn.close()
           

@app.put('/api/tasks/<int:id>')
@jwt_required()
def change_status_tasks(id):

    user_id = get_jwt_identity()
    conn = get_conn()
    cursor = conn.cursor(dictionary=True) 
    data = request.json
    allowed_status = ["undone", "in_progress", "done"]


    if not data:
        return jsonify({"error": "json body required"}), 400
    
    if "status" not in data:
        return jsonify({"error": "status required"}), 400

    if data['status'] not in allowed_status:
        return jsonify({"error": "status invailed"}), 400
    
    try:

        sql_query = "UPDATE tasks SET status = %s WHERE user_id = %s AND id = %s"

        cursor.execute(sql_query,(
            data['status'],
            user_id,
            id
        )
        )
    
        conn.commit()
        return jsonify({"message": "updated"})
        
    finally:
        cursor.close()
        conn.close()

@app.delete('/api/tasks/<int:id>')
@jwt_required()
def delete_task(id):

    user_id = get_jwt_identity()
    conn = get_conn()
    cursor = conn.cursor(dictionary=True) 

    try:

        sql_query = "DELETE FROM tasks WHERE user_id = %s AND id = %s"

        cursor.execute(sql_query,(
           user_id,
           id,
        )
        )

        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "task not found"}), 400
    
        return jsonify({"message": "deleted"})
        
    finally:
        cursor.close()
        conn.close()



if __name__ == "__main__":
    init_schema()
    app.run(host="0.0.0.0",port=5000,debug=False)