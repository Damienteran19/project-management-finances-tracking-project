<<<<<<< HEAD
Expense and Budget Tracking Application

Overview

This is a Flask-based Expense and Budget Tracking API that allows users to:

Add and delete expenses

View expense history

Set budgets for different categories

This project is designed to connect with a PostgreSQL database, which is already hosted and accessible remotely.

Features

✅ User Authentication - Secure login/logout system
✅ Expense Management - Add, delete, and retrieve expenses
✅ Budget Tracking - Set spending limits per category
✅ Remote Access - Users connect to a shared PostgreSQL database
✅ Blazor Frontend Compatible - Ready for integration with Blazor UI

Requirements

1️⃣ Install Dependencies

First, install the required Python dependencies:

pip install -r requirements.txt

2️⃣ Connect to the Remote Database

Since the database is already created and accessible, users do NOT need to create one. Instead, they should use the following connection details:

Parameter                                            Value
Host                                                192.168.1.77
Port                                                5432
Database                                            expense_tracker
User                                                postgres
Password                                            Expensetracking


3️⃣ Running the Flask API

Run the Flask API using:

python app.py

It will start running on:

http://192.168.1.77:5000/

Test API Endpoints

Check if server is running: GET /

Get expenses for a user: GET /expenses/{user_id}

Add an expense: POST /expenses/add

Delete an expense: DELETE /expenses/delete/{expense_id}

4️⃣ Accessing the Database via pgAdmin

Users can connect using pgAdmin:

Open pgAdmin

Click Add New Server

Use the following settings:

Host: 192.168.1.77

Port: 5432

Database: expense_tracker

Username: postgres

Password: Expensetracking

Click Save & Connect
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── config.py              # Configuration settings (e.g., database, secret key)
│   ├── models.py              # Database models and schema definitions
│   ├── routes/                # API route definitions
│   │   ├── auth.py            # User authentication (signup, login, logout)
│   │   ├── expenses.py        # Expense management routes
│   │   └── budgets.py         # Budget and investment tracking routes
│   ├── requirements.txt       # Python dependencies
│   └── setup_database.sql     # SQL script for database setup
└── frontend/
    ├── Program.cs             # Blazor app entry point
    ├── Startup.cs             # Blazor configuration
    ├── Pages/                 # Razor pages (e.g., Index.razor, Dashboard.razor)
    └── wwwroot/               # Static files (CSS, JavaScript, images)
Collaborators
Damien Teran
Ashlyn Horton
Cristian Contreras Alvarado
Majoie Désiré Mendouga Ngandi
Hamid El messaoudi
Professor in Charge
Brian Dietrick
Contributing
Contributions to the Expense and Budget Tracking Application are welcome! If you have suggestions, improvements, or bug fixes, please:

Fork the repository.
Create a new branch for your feature or bug fix.
Commit your changes with clear messages.
Open a pull request explaining your changes.
License
This project is licensed under the MIT License. See the LICENSE file for details.

Acknowledgements
Special thanks to our professor, Brian Dietrick, for guidance and support.
Appreciation to all collaborators for their contributions and dedication to this project.
=======
```
Sprint1/
├── backups/              # Database backup files (contains SQL file for initial setup)
├── static/              # Static assets
│   ├── css/            # CSS styles
│   └── js/             # JavaScript files
├── templates/          # HTML templates
│   ├── auth/          # Authentication templates
│   ├── base.html      # Base template
│   └── home.html      # Home page template
├── auth.py            # Authentication routes
├── extensions.py      # Flask extensions
├── main.py           # Application entry point
├── models.py         # Database models
└── requirements.txt  # Python dependencies
```

## Setup Instructions

1. Create and configure environment variables:
   Create a `.env` file with:
   ```
   DATABASE_URL=postgresql://username:password@localhost:5432/Expensetracker
   SESSION_SECRET=your_secret_key
   ```

2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

3. Database Setup:

   ### Using pgAdmin:
   1. Open pgAdmin
   2. Right-click on "Databases" in the left sidebar
   3. Select "Create" > "Database..."
   4. Enter "Expensetracker" as the database name
   5. Click "Save"
   6. Right-click on the new "Expensetracker" database
   7. Select "Restore..."
   8. In the restore dialog:
      - Format: Choose "Plain"
      - Filename: Browse to `backups/db_backup_20250214_084341.sql`
      - Click "Restore"

   ### Using Command Line (psql):
   ```bash
   # Create database
   psql -U your_username -c "CREATE DATABASE Expensetracker;"

   # Import the backup
   psql -U your_username -d Expensetracker -f backups/ExpenseTrackr.sql
   ```

4. Run the application:
   ```bash
   python main.py


5. More Command Line Usage:

pip install -r requirements.txt

## 🔹 Step-by-Step Database Setup Commands
### 1️⃣ Install Dependencies (If Not Installed)
Before starting, ensure you have the required dependencies:  
```sh
pip install flask flask-sqlalchemy flask-login psycopg2-binary werkzeug
```
🔹 This installs Flask, SQLAlchemy (ORM for DB), Flask-Login (for auth), Psycopg2 (PostgreSQL adapter), and Werkzeug (for password hashing).  

```sh
pip install -r requirements.txt
```
---

### 2️⃣ Start PostgreSQL Server**
If PostgreSQL is not running, start it:  
```sh
sudo systemctl start postgresql  # For Linux (Ubuntu)
brew services start postgresql   # For macOS (Homebrew)
```
🔹 This ensures that PostgreSQL is up and running.

---

### 3️⃣ Access PostgreSQL Shell**
Now, log into the PostgreSQL interactive shell:  
```sh
psql -U postgres
```
🔹 This logs in as the default `postgres` user. If you set a different user, replace `postgres` with your username. 

---

### 4️⃣ Create a New Database
Inside `psql`, create your database:  
```sql
CREATE DATABASE Expensetracker;
```
🔹 **This creates a database named `Expensetracker`.

---

### 5️⃣ Connect to the New Database
After creating the database, connect to it:  
```sql
\c Expensetracker;
```
🔹 This switches to using `Expensetracker` as the active database.

---

### 6️⃣ Create a New User (Optional but Recommended)**
To improve security, create a new database user instead of using `postgres`:  
```sql
CREATE USER myuser WITH PASSWORD 'mypassword';
ALTER ROLE myuser SET client_encoding TO 'utf8';
ALTER ROLE myuser SET default_transaction_isolation TO 'read committed';
ALTER ROLE myuser SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE Expensetracker TO myuser;
```
🔹 Replace `myuser` and `mypassword` with your actual credentials. 

---

### 7️⃣ Update `DATABASE_URL` in Environment Variables
You must tell Flask where to find the database. Set this in your terminal (temporary for session) or inside a `.env` file:  
```sh
export DATABASE_URL="postgresql://myuser:mypassword@localhost:5432/Expensetracker"
```
🔹 This lets Flask know how to connect to your PostgreSQL database.

---

### 8️⃣ Initialize Database Tables (Run from Your Project Folder)
Now, ensure the database schema is created:  
```sh
python -c "from main import db, app; with app.app_context(): db.create_all()"
```
🔹 This runs `db.create_all()` inside the Flask app context, creating all tables based on the models.**  

---

### 9️⃣ Verify Database Tables
To check if the tables were created correctly, go back to `psql`:  
```sh
psql -U myuser -d Expensetracker
```
Then list tables:  
```sql
\dt;
```
🔹 If you see a table named `user`, you're good to go! 🎉  

---

### 🔹 BONUS: Useful Commands for Managing the Database
✅ Check All Databases:**  
```sql
\l
```
✅ Delete (Drop) a Database:
```sql
DROP DATABASE Expensetracker;
```
✅ Exit `psql`:
```sh
\q
```
>>>>>>> Hamid
