#Created by Damien Teran

from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from flask_bcrypt import Bcrypt  # <-- Import Bcrypt

app = Flask(__name__)
CORS(app)  # Allow connections from frontend
bcrypt = Bcrypt(app)  # <-- Initialize Bcrypt

# ✅ Connect to PostgreSQL
def connect_db():
    return psycopg2.connect(
        dbname="expense_tracker",
        user="postgres",
        password="Expensetracking",
        host="192.168.1.77",
        port="5432"
    )

# ✅ Default Route
@app.route("/", methods=["GET"])
def home():
    return "Flask Server is Running!", 200

# ✅ Sign Up Endpoint
@app.route("/signup", methods=["POST"])
def signup():
    """
    API endpoint to register a new user.
    Expects JSON payload with 'username' and 'password'.
    """
    data = request.get_json()

    # Validate that both username and password are provided
    if not data or "username" not in data or "password" not in data:
        return jsonify({"error": "Username and password required"}), 400

    username = data["username"]
    password = data["password"]

    conn = None
    try:
        conn = connect_db()
        cursor = conn.cursor()

        # Check if the username already exists
        cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
        if cursor.fetchone():
            return jsonify({"error": "Username already exists"}), 400

        # Hash the password using Bcrypt
        password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

        # Insert the new user into the 'users' table
        insert_query = """
            INSERT INTO users (username, password_hash)
            VALUES (%s, %s)
            RETURNING id;
        """
        cursor.execute(insert_query, (username, password_hash))
        new_user = cursor.fetchone()
        conn.commit()

        return jsonify({
            "message": "User registered successfully!",
            "user_id": new_user[0]  # Since we're using the default cursor, new_user is a tuple
        }), 201

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": "An error occurred during registration", "details": str(e)}), 500

    finally:
        if conn:
            cursor.close()
            conn.close()

# ✅ Get All Expenses for a User
@app.route("/expenses/<int:user_id>", methods=["GET"])
def get_expenses(user_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses WHERE user_id = %s", (user_id,))
    expenses = cursor.fetchall()
    conn.close()

    expense_list = [
        {
            "id": exp[0],
            "user_id": exp[1],
            "description": exp[2],
            "amount": exp[3],
            "category": exp[4],
            "date": str(exp[5])
        } for exp in expenses
    ]
    return jsonify(expense_list)

# ✅ Add a New Expense
@app.route("/expenses/add", methods=["POST"])
def add_expense():
    data = request.json
    user_id = data["user_id"]
    description = data["description"]
    amount = data["amount"]
    category = data["category"]

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (user_id, description, amount, category, date) VALUES (%s, %s, %s, %s, NOW())",
        (user_id, description, amount, category)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Expense added successfully!"})

# ✅ Delete an Expense
@app.route("/expenses/delete/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Expense deleted successfully!"})

# ✅ Run Flask Server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)  # Make Flask accessible on the network
