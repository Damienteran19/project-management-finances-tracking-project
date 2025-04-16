import os
import logging
import secrets
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create the app
app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:password0306@localhost:5432/expenses_test"
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# Set the secret key with a default value if the environment variable is not set
default_secret_key = secrets.token_hex(16)  # Generates a random hex key
app.secret_key = os.environ.get("SESSION_SECRET", default_secret_key)

# Initialize extensions (Move these up to avoid circular imports)
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Use Migrate with the app and db
migrate = Migrate(app, db)

# Import models and routes after initializing extensions
from models import User, Expense, Budget  # ✅ Import after db is initialized
import routes

# Create database tables if they don’t exist
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
