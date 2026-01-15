import mysql.connector

def init_db(password):
    # MySQL connection parameters
    DATABASE_CONFIG = {
        'host': 'localhost',
        'user': 'root',
        'password': password,
    }

    conn = mysql.connector.connect(**DATABASE_CONFIG)
    cursor = conn.cursor()

    cursor.execute("SHOW DATABASES")
    data_arr = cursor.fetchall()

    for db_name in data_arr:
        if db_name[0] == 'tasks_db':
            print(f"Database found!")
            return

    cursor.execute("DROP DATABASE IF EXISTS tasks_db")
    cursor.execute("CREATE DATABASE tasks_db")
    cursor.execute("USE tasks_db")

    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            tanggal VARCHAR(255),
            task_name VARCHAR(255),
            description TEXT,
            type ENUM('Important', 'Urgent', 'Regular'),
            status ENUM('Active', 'Deleted', 'Done'),
            last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
        );
    ''')

    conn.commit()
    conn.close()
    print("Database created and initialized.")

if __name__ == "__main__":
    pwd = input("Enter MySQL root password: ")
    init_db(pwd)