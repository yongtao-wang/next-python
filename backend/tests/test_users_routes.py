import pytest


def test_get_users_authenticated(authenticated_client):
    """Test getting users list when authenticated"""
    response = authenticated_client.get("/users/")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1  # At least the test user
    
    # Check first user structure
    user = data[0]
    assert "id" in user
    assert "username" in user
    assert "email" in user
    assert "is_active" in user
    assert "created_at" in user


def test_get_users_unauthenticated(client):
    """Test getting users list without authentication"""
    response = client.get("/users/")
    
    assert response.status_code == 403  # Should require authentication


def test_get_specific_user_authenticated(authenticated_client):
    """Test getting specific user when authenticated"""
    # First get the list to find a user ID
    users_response = authenticated_client.get("/users/")
    users = users_response.json()
    user_id = users[0]["id"]
    
    # Get specific user
    response = authenticated_client.get(f"/users/{user_id}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert "username" in data
    assert "email" in data


def test_get_specific_user_not_found(authenticated_client):
    """Test getting non-existent user"""
    response = authenticated_client.get("/users/999999")
    
    assert response.status_code == 404
    assert "User not found" in response.json()["detail"]


def test_get_specific_user_unauthenticated(client):
    """Test getting specific user without authentication"""
    response = client.get("/users/1")
    
    assert response.status_code == 403  # Should require authentication
