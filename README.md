Expense and Budget Tracking Application
Overview
The Expense and Budget Tracking Application is a robust financial management tool designed to help users keep track of their expenses, income, regular subscriptions, and planned investments. This application provides a secure and user-friendly platform to monitor personal finances, set budgets, and gain insights through a dynamic dashboard.

Users can create an account using a unique username and password. For security, passwords are hashed using Bcrypt before being stored. The backend of the application is built with Python and Flask, while the frontend is developed using Blazor.

Table of Contents
Features
Technologies
Installation
Backend Setup
Frontend Setup
Usage
Project Structure
Collaborators
Professor in Charge
Contributing
License
Acknowledgements
Features
User Registration and Authentication:
Secure sign-up and log-in functionality.
Passwords are securely hashed using Bcrypt.
Expense Tracking:
Add, edit, and delete expense records.
Categorize expenses to monitor spending habits.
Income Tracking:
Record income from various sources.
Regular Subscriptions:
Track recurring expenses such as subscriptions and memberships.
Planned Investments:
Keep track of future investments and financial planning.
Dashboard:
Visual overview of financial data with charts and summaries.
Technologies
Backend:
Python
Flask
Flask-Login (for managing user sessions)
Bcrypt (for password hashing)
Frontend:
Blazor
Database:
PostgreSQL (or any SQL-based database, with SQL scripts provided for setup)
Other Tools:
Git for version control
Installation
Backend Setup
Clone the Repository:

bash
Copy
Edit
git clone https://github.com/yourusername/expense-budget-tracker.git
cd expense-budget-tracker/backend
Create and Activate a Virtual Environment:

bash
Copy
Edit
python3 -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
Install Dependencies:

bash
Copy
Edit
pip install -r requirements.txt
Configure Database Settings:

Update your database connection details (host, database name, user, and password) in your configuration file (e.g., config.py or a .env file).
Initialize the Database:

Run the provided SQL script to create the necessary tables:

bash
Copy
Edit
psql -U your_db_user -d your_db_name -f setup_database.sql
Run the Flask Application:

bash
Copy
Edit
python app.py
Frontend Setup
Navigate to the Frontend Directory:

bash
Copy
Edit
cd ../frontend
Ensure .NET SDK is Installed:

Make sure you have the latest .NET SDK installed for Blazor development.
Build and Run the Blazor Application:

bash
Copy
Edit
dotnet run
Usage
Access the Application:

Open your web browser and navigate to the URL provided by the backend (e.g., http://localhost:5000) and the frontend (e.g., http://localhost:5001).
User Registration:

Click on the sign-up option.
Provide a unique username and password.
Upon successful registration, you will receive a confirmation message.
Managing Finances:

Log in to access your personalized dashboard.
Record expenses, income, subscriptions, and planned investments.
View data summaries and charts to gain insights into your financial health.
Project Structure
bash
Copy
Edit
expense-budget-tracker/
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
