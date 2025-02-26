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
