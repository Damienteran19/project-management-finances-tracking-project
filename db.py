from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2

app = Flask(__name__)
CORS(app)  # Allow connections from frontend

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

# ✅ Get All Expenses for a User
@app.route("/expenses/<int:user_id>", methods=["GET"])
def get_expenses(user_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses WHERE user_id = %s", (user_id,))
    expenses = cursor.fetchall()
    conn.close()

    expense_list = [{"id": exp[0], "user_id": exp[1], "description": exp[2], "amount": exp[3], "category": exp[4], "date": str(exp[5])} for exp in expenses]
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
    app.run(host="0.0.0.0", port=5000, debug=True)  # Make Flask accessible in the network
