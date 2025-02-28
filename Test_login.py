import pytest
from app import app, db
from models import User
from flask_login import login_user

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
   

    # Clean up after tests (remove all data from the DB)
    with app.app_context():
        db.drop_all()

def test_login_already_authenticated(client):
    #Test that a user cannot access the login page when already authenticated.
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

    # Try accessing the login page while authenticated
    response = client.get('/login', follow_redirects=True)

    assert response.status_code == 200
    assert b'Dashboard' in response.data
    

def test_login_success(client):
    #Test login with valid credentials.
    with app.app_context():
        user = User(username="testuser", email="test@example.com")
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()

    response = client.post('/login', data={
        'username': 'testuser',
        'password': 'password123'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Dashboard' in response.data

def test_login_invalid_username(client):
    #Test login with a username that does not exist.
    response = client.post('/login', data={
        'username': 'wronguser',
        'password': 'password123'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Invalid username or password' in response.data

def test_login_invalid_password(client):
    #Test login with an incorrect password.
    with app.app_context():
        user = User(username="testuser", email="test@example.com")
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()

    response = client.post('/login', data={
        'username': 'testuser',
        'password': 'wrongpassword'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Invalid username or password' in response.data

def test_login_empty_fields(client):
    #Test login with empty username and password fields.
    response = client.post('/login', data={
        'username': '',
        'password': ''
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Invalid username or password' in response.data  

def test_login_required_redirect(client):
    #Test that accessing the dashboard without login redirects to login page.
    response = client.get('/dashboard', follow_redirects=True)

    assert response.status_code == 200
    assert b'Login' in response.data 

def test_logout(client):
    #Test logout functionality.
    with app.app_context():
        user = User(username="testuser", email="test@example.com")
        user.set_password("password123")    
        db.session.add(user)
        db.session.commit()

    # Login the user first
    client.post('/login', data={
        'username': 'testuser',
        'password' : 'password123'
    }, follow_redirects=True)

    # Logout the user
    response = client.get('/logout', follow_redirects=True)

    assert response.status_code == 200
    assert b'Login' in response.data