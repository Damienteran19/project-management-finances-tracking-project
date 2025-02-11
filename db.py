import psycopg2

def connect_db():
    conn = psycopg2.connect(
        dbname="expense_tracker",
        user="postgres",  # 
        password="Expensetracking",  
        host="192.168.1.77",  # Use IP address if remote
        port="5432"  # Default PostgreSQL port
    )
    return conn

if __name__ == "__main__":
    conn = connect_db()
    print("Database connected successfully!")
    conn.close()
