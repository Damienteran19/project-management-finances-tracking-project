from flask import Flask, render_template
import os
import logging
from extensions import db, login_manager
from models import User
from auth import auth_bp

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app():
    app = Flask(__name__)
    logger.info("Creating Flask application")

    app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")  # Change this in production

    # Configure the SQLAlchemy database
    database_url = os.environ.get("DATABASE_URL", "postgresql://postgres:159123@localhost:5432/Expensetracker")
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  # To reduce overhead

    # Initialize extensions
    logger.info("Initializing database")
    db.init_app(app)

    logger.info("Initializing login manager")
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    @login_manager.user_loader
    def load_user(user_id):
        """Loads user from database"""
        return User.get_by_id(user_id)  # Using get_by_id from models.py

    # Debug route to verify server is running
    @app.route('/ping')
    def ping():
        logger.info("Ping route accessed")
        return 'pong'

    @app.route('/')
    def home():
        logger.info("Home route accessed")
        return render_template('home.html')

    # Register blueprints
    logger.info("Registering blueprints")
    app.register_blueprint(auth_bp)

    return app

app = create_app()

# Create database tables if they don’t exist
with app.app_context():
    logger.info("Ensuring database tables exist")
    try:
        db.create_all()
        logger.info("Database tables are ready")
    except Exception as e:
        logger.error(f"Error creating database tables: {str(e)}")

if __name__ == '__main__':
    logger.info("Starting Flask application")
    app.run(host='0.0.0.0', port=5000, debug=True)
