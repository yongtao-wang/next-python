.PHONY: help setup install dev clean test test-backend test-coverage backend frontend backend-install frontend-install

# Default target
help:
	@echo "Next Python Full-Stack Application"
	@echo ""
	@echo "Available commands:"
	@echo "  setup           - Initial project setup (backend + frontend)"
	@echo "  install         - Install all dependencies"
	@echo "  dev             - Start development servers (backend + frontend)"
	@echo "  backend         - Start only backend server"
	@echo "  frontend        - Start only frontend server"
	@echo "  backend-install - Install backend dependencies"
	@echo "  frontend-install- Install frontend dependencies"
	@echo "  test            - Run all backend tests"
	@echo "  test-backend    - Run backend tests (simple)"
	@echo "  test-coverage   - Run backend tests with coverage report"
	@echo "  clean           - Clean build artifacts"
	@echo ""

# Setup everything
setup:
	@echo "🚀 Setting up Next Python application..."
	./setup.sh

# Install dependencies
install: backend-install frontend-install

# Install backend dependencies
backend-install:
	@echo "📦 Installing backend dependencies..."
	cd backend && uv venv && uv sync

# Install frontend dependencies
frontend-install:
	@echo "📦 Installing frontend dependencies..."
	cd frontend && npm install

# Start development servers
dev:
	@echo "🚀 Starting development servers..."
	./start-dev.sh

# Start only backend
backend:
	@echo "📱 Starting backend server..."
	cd backend && source .venv/bin/activate && python run.py

# Start only frontend
frontend:
	@echo "🌐 Starting frontend server..."
	cd frontend && npm run dev

# Run tests
test:
	@echo "🧪 Running backend tests..."
	cd backend && source .venv/bin/activate && python run_tests.py

# Run only backend tests
test-backend:
	@echo "🧪 Running backend tests..."
	cd backend && source .venv/bin/activate && pytest -v

# Run tests with coverage
test-coverage:
	@echo "🧪 Running backend tests with coverage..."
	cd backend && source .venv/bin/activate && pytest --cov=app --cov-report=term-missing --cov-report=html

# Clean build artifacts
clean:
	@echo "🧹 Cleaning build artifacts..."
	cd backend && rm -rf __pycache__ .pytest_cache *.pyc .coverage htmlcov
	cd frontend && rm -rf .next node_modules/.cache dist
	@echo "✅ Clean complete"
