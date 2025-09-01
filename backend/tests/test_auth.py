import pytest
from app.auth import verify_password, get_password_hash, create_access_token, verify_token
from datetime import timedelta


def test_password_hashing():
    """Test password hashing and verification"""
    password = "testpassword123"
    hashed = get_password_hash(password)
    
    # Password should be hashed (different from original)
    assert hashed != password
    
    # Should verify correctly
    assert verify_password(password, hashed) is True
    
    # Wrong password should fail
    assert verify_password("wrongpassword", hashed) is False


def test_create_access_token():
    """Test JWT token creation"""
    data = {"sub": "testuser"}
    token = create_access_token(data)
    
    # Token should be a string
    assert isinstance(token, str)
    assert len(token) > 0
    
    # Should contain dots (JWT format)
    assert token.count(".") == 2


def test_create_access_token_with_expiry():
    """Test JWT token creation with custom expiry"""
    data = {"sub": "testuser"}
    expires_delta = timedelta(minutes=15)
    token = create_access_token(data, expires_delta)
    
    assert isinstance(token, str)
    assert len(token) > 0


def test_verify_token():
    """Test JWT token verification"""
    data = {"sub": "testuser"}
    token = create_access_token(data)
    
    # Should verify and return username
    username = verify_token(token)
    assert username == "testuser"
    
    # Invalid token should return None
    invalid_token = "invalid.token.here"
    result = verify_token(invalid_token)
    assert result is None


def test_verify_token_expired():
    """Test verification of expired token"""
    data = {"sub": "testuser"}
    # Create token that expires immediately
    expires_delta = timedelta(seconds=-1)
    token = create_access_token(data, expires_delta)
    
    # Should return None for expired token
    result = verify_token(token)
    assert result is None
