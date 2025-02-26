import os
import logging
import secrets
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from sqlalchemy.orm import DeclarativeBase

# Configure logging
logging.basicConfig(level=logging.DEBUG)

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)
login_manager = LoginManager()

# Create the app
app = Flask(__name__)

# Set the secret key with a default value if the environment variable is not set
default_secret_key = secrets.token_hex(16)  # Generates a random hex key
app.secret_key = os.environ.get("SESSION_SECRET", default_secret_key)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:password0306@localhost:5432/expenses_test"
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# Initialize extensions
db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'login'

with app.app_context():
    import models
    import routes
    db.create_all()
