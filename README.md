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
