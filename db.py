from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2

app = Flask(__name__)
CORS(app)  # Allow connections from frontend

# ✅ Connect to PostgreSQL
def connect_db():
    try:
        conn = psycopg2.connect(
            dbname="expense_tracker",
            user="postgres",
            password="Expensetracking",
            host="10.33.100.100",
            port="5432"
        )
        return conn
    except psycopg2.OperationalError as e:
        print(f"❌ Database connection failed: {e}")
        return None  # Return None if the connection fails

# ✅ Check DB connection at startup
conn = connect_db()
if conn is None:
    print("❌ Server not starting because database connection failed!")
    exit(1)  # Stop Flask from running if DB connection fails

# ✅ Default Route
@app.route("/", methods=["GET"])
def home():
    return "Flask Server is Running and Connected to Database!", 200

# ✅ Get All Expenses for a User
@app.route("/expenses/<int:user_id>", methods=["GET"])
def get_expenses(user_id):
    conn = connect_db()
    if conn is None:
        return jsonify({"error": "Database connection failed"}), 500

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses WHERE user_id = %s", (user_id,))
    expenses = cursor.fetchall()
    conn.close()

    expense_list = [{"id": exp[0], "user_id": exp[1], "description": exp[2], "amount": exp[3], "category": exp[4], "date": str(exp[5])} for exp in expenses]
    return jsonify(expense_list)

# ✅ Run Flask Server
if __name__ == "__main__":
    print("✅ Server started successfully and connected to the database!")
    app.run(host="0.0.0.0", port=5000, debug=True)
