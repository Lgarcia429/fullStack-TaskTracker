import psycopg2

def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="taskTracker",
        user="luisgarcia",  # 👈 Replace this
        password=""                 # 👈 Leave blank if you didn’t set one
    )
    return conn

def list_tables():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
    """)
    tables = cur.fetchall()
    cur.close()
    conn.close()
    
    print("📋 Tables in database:")
    for table in tables:
        print(f"- {table[0]}")

def list_taskTable():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM tasks
    """)
    tableInfo = cur.fetchall()
    conn.commit()
    cur.close()
    conn.close()
    print(tableInfo)
    

def addTask():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO tasks
        VALUES (2, 'second Task', False)
    """)
    conn.commit()
    cur.close()
    conn.close()


if __name__ == "__main__":
    try:
        conn = get_db_connection()
        print("✅ Connected to database!")
        ##list_tables()
        addTask()
        list_taskTable()
        conn.close()
    except Exception as e:
        print("❌ Failed to connect to database:")
        print(e)


