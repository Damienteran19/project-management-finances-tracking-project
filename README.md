# Expense and Budget Tracking Application

## Project Overview
This application is designed to help users track their expenses and manage budgets effectively. It includes features such as user authentication, expense tracking, and budget management.

---

## Project Structure

```
Sprint1/
├── backups/              # Database backup files (contains SQL file for initial setup)
├── static/               # Static assets
│   ├── css/              # CSS styles
│   └── js/               # JavaScript files
├── templates/            # HTML templates
│   ├── auth/             # Authentication templates
│   ├── base.html         # Base template
│   └── home.html         # Home page template
├── auth.py               # Authentication routes
├── extensions.py         # Flask extensions
├── main.py               # Application entry point
├── models.py             # Database models
└── requirements.txt      # Python dependencies
```

---

## Setup Instructions

### 1. Environment Configuration
Create a `.env` file in the root directory with the following content:
```
DATABASE_URL=postgresql://username:password@localhost:5432/Expensetracker
SESSION_SECRET=your_secret_key
```

Replace `username`, `password`, and `your_secret_key` with your actual database credentials and a secure session secret.

---

### 2. Install Dependencies
Run the following command to install the required Python packages:
```bash
pip install -r requirements.txt
```

---

### 3. Database Setup

#### Option 1: Using pgAdmin
1. Open pgAdmin.
2. Right-click on "Databases" in the left sidebar and select "Create" > "Database...".
3. Enter `Expensetracker` as the database name and click "Save".
4. Right-click on the new `Expensetracker` database and select "Restore...".
5. In the restore dialog:
   - Format: Choose "Plain".
   - Filename: Browse to `backups/db_backup_20250214_084341.sql`.
   - Click "Restore".

#### Option 2: Using Command Line (psql)
```bash
# Create the database
psql -U your_username -c "CREATE DATABASE Expensetracker;"

# Import the backup
psql -U your_username -d Expensetracker -f backups/ExpenseTrackr.sql
```

---

### 4. Run the Application
Start the application with:
```bash
python main.py
```

---

### 5. Deployment (Heroku Example)
1. Install the Heroku CLI and log in:
   ```bash
   heroku login
   ```

2. Create a new Heroku app:
   ```bash
   heroku create
   ```

3. Add a PostgreSQL database to your app:
   ```bash
   heroku addons:create heroku-postgresql:hobby-dev
   ```

4. Set environment variables:
   ```bash
   heroku config:set SESSION_SECRET=your_secret_key
   ```

5. Deploy the app:
   ```bash
   git push heroku main
   ```

6. Run database migrations:
   ```bash
   heroku run python -c "from main import db, app; with app.app_context(): db.create_all()"
   ```

---

## API Documentation

### Authentication Endpoints
#### POST `/login`
- **Request Body**:
  ```json
  {
    "username": "user123",
    "password": "password123"
  }
  ```
- **Response**:
  - `200 OK`: Login successful.
  - `401 Unauthorized`: Invalid credentials.

#### POST `/register`
- **Request Body**:
  ```json
  {
    "username": "user123",
    "password": "password123",
    "email": "user@example.com"
  }
  ```
- **Response**:
  - `201 Created`: Registration successful.
  - `400 Bad Request`: Validation error.

---

### Expense Endpoints
#### GET `/expenses`
- **Response**:
  ```json
  [
    {
      "id": 1,
      "amount": 50.0,
      "category": "Food",
      "date": "2025-04-21"
    }
  ]
  ```

#### POST `/expenses`
- **Request Body**:
  ```json
  {
    "amount": 50.0,
    "category": "Food",
    "date": "2025-04-21"
  }
  ```
- **Response**:
  - `201 Created`: Expense added.
  - `400 Bad Request`: Validation error.

---

### Error Codes
- `400 Bad Request`: Invalid input.
- `401 Unauthorized`: Authentication required.
- `404 Not Found`: Resource not found.
- `500 Internal Server Error`: Server error.

---

## Database Initialization Script
Run the following script to initialize the database tables:
```bash
python -c "from main import db, app; with app.app_context(): db.create_all()"
```

---

## Testing
Run the test suite with:
```bash
pytest
```

Ensure all tests pass before deploying.

---

## Additional Notes
- Use `psql` commands to manage the database:
  - List databases: `\l`
  - Connect to a database: `\c Expensetracker`
  - List tables: `\dt`
  - Exit: `\q`
- For local development, ensure PostgreSQL is running:
  ```bash
  sudo systemctl start postgresql  # Linux
  brew services start postgresql   # macOS
  ```

--- 

🎉 **You're all set!** Happy tracking!
