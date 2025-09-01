# Backend Testing Guide

## Overview

The backend has comprehensive unit tests covering all major functionality including authentication, user management, database operations, and API endpoints.

## Test Structure

```bash
tests/
├── __init__.py              # Test package
├── conftest.py              # Test configuration and fixtures
├── test_main.py             # Main app endpoints tests
├── test_auth.py             # Authentication utility tests
├── test_auth_routes.py      # Authentication API tests
├── test_users_routes.py     # User management API tests
├── test_dashboard_routes.py # Dashboard API tests
├── test_database.py         # Database model tests
└── test_schemas.py          # Pydantic schema tests
```

## Running Tests

### Quick Commands

```bash
# Run all tests
make test

# Run tests with detailed output
make test-backend

# Run tests with coverage report
make test-coverage

# Direct pytest commands
cd backend
source .venv/bin/activate
pytest                      # Simple run
pytest -v                   # Verbose output
pytest --cov=app           # With coverage
pytest tests/test_auth.py   # Specific test file
```

### Test Script

```bash
cd backend
source .venv/bin/activate
python run_tests.py
```

## Test Categories

### 1. Main Application Tests (`test_main.py`)

- Root endpoint functionality
- Health check endpoint
- CORS headers
- API documentation availability

### 2. Authentication Utilities (`test_auth.py`)

- Password hashing and verification
- JWT token creation and validation
- Token expiration handling
- Invalid token handling

### 3. Authentication Routes (`test_auth_routes.py`)

- User registration (success and failure cases)
- User login (success and failure cases)
- Current user retrieval
- Token validation
- Duplicate username/email handling

### 4. User Management Routes (`test_users_routes.py`)

- List all users (authenticated)
- Get specific user
- User not found handling
- Authentication requirements

### 5. Dashboard Routes (`test_dashboard_routes.py`)

- Dashboard apps retrieval
- Dashboard statistics
- Content validation
- Authentication requirements

### 6. Database Tests (`test_database.py`)

- Database connection
- User model CRUD operations
- Unique constraints
- Database dependency injection

### 7. Schema Tests (`test_schemas.py`)

- Pydantic model validation
- Required field validation
- Email format validation
- Password field exclusion
- Optional field handling

## Test Fixtures

### Available Fixtures (defined in `conftest.py`)

- `client`: FastAPI test client with test database
- `test_user`: Sample user data for testing
- `authenticated_client`: Pre-authenticated test client with JWT token

### Example Usage

```python
def test_example(client, test_user):
    response = client.post("/auth/register", json=test_user)
    assert response.status_code == 200

def test_authenticated_example(authenticated_client):
    response = authenticated_client.get("/dashboard/apps")
    assert response.status_code == 200
```

## Test Database

Tests use an in-memory SQLite database that is:

- Created fresh for each test
- Isolated between tests
- Automatically cleaned up after each test
- Fast and doesn't affect development data

## Coverage Reports

Coverage reports are generated in multiple formats:

- Terminal output (with `--cov-report=term-missing`)
- HTML report in `htmlcov/` directory

### Viewing HTML Coverage Report

```bash
cd backend
source .venv/bin/activate
pytest --cov=app --cov-report=html
open htmlcov/index.html  # On macOS
```

## Test Configuration

Configuration is managed through:

- `pytest.ini`: Pytest settings
- `conftest.py`: Fixtures and test setup
- Environment variable overrides for testing

## Adding New Tests

### Test File Template

```python
import pytest

def test_new_functionality(client):
    """Test description"""
    response = client.get("/new-endpoint")
    assert response.status_code == 200
    
def test_authenticated_functionality(authenticated_client):
    """Test that requires authentication"""
    response = authenticated_client.post("/protected-endpoint")
    assert response.status_code == 200

def test_validation_error(client):
    """Test error handling"""
    response = client.post("/endpoint", json={"invalid": "data"})
    assert response.status_code == 400
```

### Best Practices

1. **Test Names**: Use descriptive names starting with `test_`
2. **Docstrings**: Include brief description of what is being tested
3. **Assertions**: Use clear assertions with meaningful error messages
4. **Test Data**: Use fixtures for consistent test data
5. **Edge Cases**: Test both success and failure scenarios
6. **Authentication**: Use `authenticated_client` for protected endpoints

## Current Test Coverage

The test suite covers:

- ✅ Authentication (registration, login, JWT)
- ✅ User management (CRUD operations)
- ✅ Database models and relationships
- ✅ API endpoint responses
- ✅ Error handling and validation
- ✅ Security (authentication required)
- ✅ Schema validation

## Running Tests in CI/CD

Tests can be easily integrated into CI/CD pipelines:

```yaml
# Example GitHub Actions
- name: Run Backend Tests
  run: |
    cd backend
    uv sync
    pytest --cov=app --cov-report=xml
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure virtual environment is activated
2. **Database Errors**: Tests use isolated in-memory database
3. **Token Errors**: Check JWT secret key consistency
4. **Dependency Errors**: Run `uv sync` to install test dependencies

### Debug Mode

Run tests with more verbose output:

```bash
pytest -v -s --tb=long
```
