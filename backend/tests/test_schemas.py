import pytest
from app.schemas import UserCreate, UserResponse, UserLogin, Token, TokenData
from pydantic import ValidationError


def test_user_create_schema():
    """Test UserCreate schema validation"""
    valid_data = {
        "username": "testuser",
        "email": "test@example.com",
        "full_name": "Test User",
        "password": "password123"
    }
    
    user = UserCreate(**valid_data)
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.full_name == "Test User"
    assert user.password == "password123"


def test_user_create_schema_optional_full_name():
    """Test UserCreate schema with optional full_name"""
    valid_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    }
    
    user = UserCreate(**valid_data)
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.full_name is None
    assert user.password == "password123"


def test_user_create_schema_invalid_email():
    """Test UserCreate schema with invalid email"""
    invalid_data = {
        "username": "testuser",
        "email": "invalid-email",
        "password": "password123"
    }
    
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any(error["loc"] == ("email",) for error in errors)


def test_user_create_schema_missing_required():
    """Test UserCreate schema with missing required fields"""
    # Missing username
    with pytest.raises(ValidationError):
        UserCreate(email="test@example.com", password="password123")
    
    # Missing email
    with pytest.raises(ValidationError):
        UserCreate(username="testuser", password="password123")
    
    # Missing password
    with pytest.raises(ValidationError):
        UserCreate(username="testuser", email="test@example.com")


def test_user_login_schema():
    """Test UserLogin schema validation"""
    valid_data = {
        "username": "testuser",
        "password": "password123"
    }
    
    login = UserLogin(**valid_data)
    assert login.username == "testuser"
    assert login.password == "password123"


def test_user_login_schema_missing_fields():
    """Test UserLogin schema with missing fields"""
    # Missing username
    with pytest.raises(ValidationError):
        UserLogin(password="password123")
    
    # Missing password
    with pytest.raises(ValidationError):
        UserLogin(username="testuser")


def test_token_schema():
    """Test Token schema validation"""
    valid_data = {
        "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "token_type": "bearer"
    }
    
    token = Token(**valid_data)
    assert token.access_token == "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
    assert token.token_type == "bearer"


def test_token_data_schema():
    """Test TokenData schema validation"""
    # With username
    token_data = TokenData(username="testuser")
    assert token_data.username == "testuser"
    
    # Without username (optional)
    token_data = TokenData()
    assert token_data.username is None


def test_user_response_schema_excludes_password():
    """Test that UserResponse schema doesn't include password fields"""
    # This test ensures we don't accidentally expose password fields
    from app.schemas import UserResponse
    
    # Get the model fields
    fields = UserResponse.model_fields
    
    # Password fields should not be present
    assert "password" not in fields
    assert "hashed_password" not in fields
    
    # But other fields should be present
    assert "id" in fields
    assert "username" in fields
    assert "email" in fields
    assert "full_name" in fields
    assert "is_active" in fields
    assert "created_at" in fields
    assert "updated_at" in fields
