from flask import Flask, request, jsonify
from flask_cors import CORS
from db import get_db_connection

app = Flask(__name__)
CORS(app)  # Enables frontend access

@app.route("/")
def home():
    return "Task Tracker API"

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    tasks = [{"id": row[0], "title": row[1], "completed": row[2]} for row in rows]
    return jsonify(tasks)

# 📝 POST method: add a new task
@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json()  # Expect JSON like: { "title": "Buy groceries" }
    title = data.get("title")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (title, completed) VALUES (%s, %s) RETURNING id", (title, False))
    task_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"id": task_id, "title": title, "completed": False}), 201


@app.route('/api/delete_all_tasks', methods=['DELETE'])
def delete_all_tasks():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('DELETE FROM tasks')
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'message': 'All tasks deleted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route("/api/tasks/<int:task_id>", methods=['PATCH'])
def markComplete(task_id):
    data = request.get_json()
    completed = data.get("completed", False)

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE tasks SET completed = %s WHERE id = %s RETURNING id, title, completed",
        (completed, task_id)
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()

    if not row: 
        return jsonify({"error": "Task not found"}), 404
    
    return jsonify({"id": row[0], "title":row[1], "completed":row[2]})



if __name__ == "__main__":
    app.run(debug=True)