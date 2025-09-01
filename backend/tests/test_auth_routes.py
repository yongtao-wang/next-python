import pytest
from app.database import User


def test_user_registration(client, test_user):
    """Test user registration endpoint"""
    response = client.post("/auth/register", json=test_user)
    assert response.status_code == 200
    
    data = response.json()
    assert data["username"] == test_user["username"]
    assert data["email"] == test_user["email"]
    assert data["full_name"] == test_user["full_name"]
    assert data["is_active"] is True
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data
    
    # Password should not be in response
    assert "password" not in data
    assert "hashed_password" not in data


def test_user_registration_duplicate_username(client, test_user):
    """Test registration with duplicate username"""
    # Register first user
    client.post("/auth/register", json=test_user)
    
    # Try to register with same username
    duplicate_user = test_user.copy()
    duplicate_user["email"] = "different@example.com"
    
    response = client.post("/auth/register", json=duplicate_user)
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]


def test_user_registration_duplicate_email(client, test_user):
    """Test registration with duplicate email"""
    # Register first user
    client.post("/auth/register", json=test_user)
    
    # Try to register with same email
    duplicate_user = test_user.copy()
    duplicate_user["username"] = "differentuser"
    
    response = client.post("/auth/register", json=duplicate_user)
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]


def test_user_login_success(client, test_user):
    """Test successful user login"""
    # Register user first
    client.post("/auth/register", json=test_user)
    
    # Login
    login_data = {
        "username": test_user["username"],
        "password": test_user["password"]
    }
    response = client.post("/auth/login", json=login_data)
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert len(data["access_token"]) > 0


def test_user_login_wrong_username(client, test_user):
    """Test login with wrong username"""
    # Register user first
    client.post("/auth/register", json=test_user)
    
    # Try login with wrong username
    login_data = {
        "username": "wronguser",
        "password": test_user["password"]
    }
    response = client.post("/auth/login", json=login_data)
    
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]


def test_user_login_wrong_password(client, test_user):
    """Test login with wrong password"""
    # Register user first
    client.post("/auth/register", json=test_user)
    
    # Try login with wrong password
    login_data = {
        "username": test_user["username"],
        "password": "wrongpassword"
    }
    response = client.post("/auth/login", json=login_data)
    
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]


def test_get_current_user(authenticated_client):
    """Test getting current user info"""
    response = authenticated_client.get("/auth/me")
    
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data
    assert "created_at" in data


def test_get_current_user_no_token(client):
    """Test getting current user without token"""
    response = client.get("/auth/me")
    
    assert response.status_code == 403  # FastAPI returns 403 for missing auth


def test_get_current_user_invalid_token(client):
    """Test getting current user with invalid token"""
    client.headers.update({"Authorization": "Bearer invalid_token"})
    response = client.get("/auth/me")
    
    assert response.status_code == 401
