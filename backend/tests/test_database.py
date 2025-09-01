import pytest
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import User, get_db, SessionLocal


def test_database_connection():
    """Test that database connection works"""
    db = SessionLocal()
    try:
        # Simple query to test connection
        result = db.execute(text("SELECT 1")).fetchone()
        assert result[0] == 1
    finally:
        db.close()


def test_user_model_creation():
    """Test User model creation and basic operations"""
    db = SessionLocal()
    try:
        # Create a test user
        test_user = User(
            username="testdbuser",
            email="testdb@example.com",
            full_name="Test DB User",
            hashed_password="hashed_password_here",
            is_active=True
        )
        
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        
        # Check that user was created with ID
        assert test_user.id is not None
        assert test_user.username == "testdbuser"
        assert test_user.email == "testdb@example.com"
        assert test_user.is_active is True
        assert test_user.created_at is not None
        assert test_user.updated_at is not None
        
        # Test querying
        found_user = db.query(User).filter(User.username == "testdbuser").first()
        assert found_user is not None
        assert found_user.email == "testdb@example.com"
        
        # Clean up
        db.delete(test_user)
        db.commit()
        
    finally:
        db.close()


def test_user_model_unique_constraints():
    """Test that unique constraints work on User model"""
    db = SessionLocal()
    try:
        # Create first user
        user1 = User(
            username="uniqueuser",
            email="unique@example.com",
            hashed_password="password1"
        )
        db.add(user1)
        db.commit()
        
        # Try to create user with same username
        user2 = User(
            username="uniqueuser",  # Same username
            email="different@example.com",
            hashed_password="password2"
        )
        db.add(user2)
        
        # This should raise an integrity error
        with pytest.raises(Exception):  # SQLAlchemy will raise an IntegrityError
            db.commit()
        
        db.rollback()
        
        # Clean up
        db.delete(user1)
        db.commit()
        
    finally:
        db.close()


def test_get_db_dependency():
    """Test the get_db dependency function"""
    db_generator = get_db()
    db = next(db_generator)
    
    assert db is not None
    # Test that we can query
    result = db.execute(text("SELECT 1")).fetchone()
    assert result[0] == 1
    
    # Close the generator
    try:
        next(db_generator)
    except StopIteration:
        pass  # Expected behavior
