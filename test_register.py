import pytest
from app import app, db
from models import User
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

@pytest.fixture
def client():
    # Create a test client for the Flask app
    app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:Ccont7510@localhost:5432/expenses_test"
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Create all tables before running tests
    with app.app_context():
        db.create_all()

    with app.test_client() as client:
        yield client
    #yield app.test_client()

    # Clean up after tests (remove all data from the DB)
    with app.app_context():
        db.drop_all()

def test_already_authenticated(client):
    #Test that a user cannot access the register page when already authenticated.
    with app.app_context():
        user = User(username="testuser", email="test@example.com")
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()

    # Login the user first
    client.post('/login', data={
        'username': 'testuser',
        'password': 'password123'
    }, follow_redirects=True)

    # Try accessing the register page while authenticated
    response = client.get('/register', follow_redirects=True)

    assert response.status_code == 200
    assert b'Dashboard' in response.data

####success
def test_register_success(client):
    #Test that a user can register successfully
    response = client.post('/register', data={
        'username': 'new_user',
        'email': 'new_user@example.com',
        'password': 'password123'
    }, follow_redirects=True)

    # Check if redirect to login page happens
    assert response.status_code == 200
    assert b'Registration successful!' in response.data

    # Verify that the user is added to the database
    user = User.query.filter_by(username='new_user').first()
    assert user is not None
    assert user.username == 'new_user'
    assert user.email == 'new_user@example.com'



###username
def test_register_existing_username(client):
    """Test that a user cannot register with an existing username"""
    # Create an initial user with a hashed password
    with app.app_context():
        user = User(username='existing_user', email='user@example.com', password_hash=generate_password_hash('password123'))
        db.session.add(user)
        db.session.commit()

    response = client.post('/register', data={
        'username': 'existing_user',
        'email': 'new_email@example.com',
        'password': 'password123'
    }, follow_redirects=True)

    # Check for flash message for existing username
    assert response.status_code == 200
    assert b'Username already exists' in response.data

def test_register_invalid_username_empty(client):
    response = client.post('/register', data={
       'username': '',
       'email': 'valid_email@example.com',
       'password': 'password123'
    }, follow_redirects=True)

    #Check for flash message for empty username
    assert response.status_code == 200
    assert b'Please fill out this field' in response.data



###email
def test_register_existing_email(client):
    """Test that a user cannot register with an existing email"""
    # Create an initial user with a hashed password
    with app.app_context():
        user = User(username='user1', email='existing_email@example.com', password_hash=generate_password_hash('password123'))
        db.session.add(user)
        db.session.commit()

    response = client.post('/register', data={
        'username': 'new_user',
        'email': 'existing_email@example.com',
        'password': 'password123'
    }, follow_redirects=True)

    # Check for flash message for existing email
    assert response.status_code == 200
    assert b'Email already registered' in response.data

def test_register_invalid_email_empty(client):
     #Test that a user cannot register with an empty email
    response = client.post('/register', data={
        'username': 'valid_user',
        'email': '',
        'password': 'password123'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Invalid email format' in response.data 

def test_register_invalid_email_format(client):
    #Test that a user cannot register with an invalid email format
    response = client.post('/register', data={
        'username': 'valid_user',
        'email': 'invalid_email',
        'password': 'password123'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Invalid email format' in response.data


###password
def test_register_password_hashing(client):
    """Test that the password is hashed using bcrypt"""
    # Register a new user
    response = client.post('/register', data={
        'username': 'test_user',
        'email': 'test_user@example.com',
        'password': 'password123'
    }, follow_redirects=True)

    # Check that the response is successful
    assert response.status_code == 200
    assert b'Registration successful!' in response.data
    
    # Retrieve the user from the database
    user = User.query.filter_by(username='test_user').first()
    
    # Ensure that the password is hashed (it should not match the plain text password)
    assert user is not None
    assert check_password_hash(user.password_hash, 'password123')
    

def test_register_invalid_password_empty(client):
    response = client.post('/register', data={
        'username': 'valid_user',
        'email': 'valid_user@example.com',
        'password': ''
    }, follow_redirects=True)

    #Check for flash message for empty password
    assert response.status_code == 200
    assert b'Password is required' in response.data

