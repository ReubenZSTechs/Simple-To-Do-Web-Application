from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from database import init_db
import sys

# Must have password
if len(sys.argv) < 2:
    print("Usage: python3 app.py <mysql_password>")
    sys.exit(1)

sql_password = sys.argv[1]

app = Flask(__name__)
init_db(sql_password)
CORS(app)

DATABASE_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': sql_password,
    'database': 'tasks_db'
}

def get_db_connection():
    try:
        conn = mysql.connector.connect(**DATABASE_CONFIG)
        return conn
    except Exception as e:
        print(f"Error: {e}")

@app.route('/get-tasks', methods=['GET'])
def get_tasks():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""SELECT * FROM tasks WHERE status = 'Active' or status = 'Done'""")
    tasks = cursor.fetchall()
    conn.close()
    
    return jsonify(tasks)


@app.route('/add-task', methods=['POST'])
def add_task():
    data = request.json
    tanggal = data.get('tanggal')
    task_name = data.get('task_name')
    description = data.get('description')
    task_type = data.get('type')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO tasks (tanggal, task_name, description, type, status)
        VALUES (%s, %s, %s, %s, %s)
    ''', (tanggal, task_name, description, task_type, "Active"))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Task added successfully'})


@app.route('/get-task-by-id', methods=['GET'])
def get_task_by_id():
    task_id = request.args.get('task_id')

    if not task_id:
        return jsonify({'message': 'Missing task ID'})

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM tasks WHERE id = %s", (int(task_id),))
    task_data = cursor.fetchone()

    if not task_data:
        return jsonify({'message': 'Task is not found'})

    return jsonify(task_data)


@app.route('/edit-task/<int:task_id>', methods=['POST'])
def edit_task(task_id):
    data = request.json
    new_tanggal = data.get('tanggal')
    new_task_name = data.get('task_name')
    new_desc = data.get('description')
    new_type = data.get('type')


    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT status FROM tasks WHERE id = %s', (task_id,))
    task = cursor.fetchone()

    if task and task[0] == 'Done':
        return jsonify({'message': 'Cannot edit a completed task'})

    cursor.execute('''
        UPDATE tasks
        SET tanggal = %s, task_name = %s, description = %s, type = %s, last_updated = CURRENT_TIMESTAMP
        WHERE id = %s
    ''', (
        new_tanggal,
        new_task_name,
        new_desc,
        new_type,
        task_id
    ))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Task updated successfully'})



@app.route('/remove-task', methods=['POST'])
def remove_task():
    task_id = request.json.get('task_id')
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT status FROM tasks WHERE id = %s', (task_id,))
    task = cursor.fetchone()

    if not task:
        return jsonify({'message': 'Task not found'}), 404

    if task[0] == 'Done':
        return jsonify({'message': 'Cannot delete a completed task'}), 400

    cursor.execute("""UPDATE tasks SET status = 'Deleted' WHERE id = %s""", (task_id,))
    conn.commit()
    conn.close()

    return jsonify({'message': 'Task deleted successfully'})


@app.route('/mark-done', methods=['POST'])
def mark_done():
    data = request.json
    task_id = data.get('task_id')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE tasks SET status = "Done" WHERE id = %s', (task_id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Task marked as done'}), 200
    


if __name__ == '__main__':
    app.run(port=5050)
