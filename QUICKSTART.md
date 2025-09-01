# Quick Start Guide

## Prerequisites
- Python 3.8+
- Node.js 18+
- UV (Python package manager)

## Quick Start Commands

### Option 1: Automated Setup (Easiest)
```bash
cd /Users/yongtao/Codes/next-python
./setup.sh
./start-dev.sh
```

### Option 2: Using Make
```bash
cd /Users/yongtao/Codes/next-python
make setup
make dev
```

### Option 3: Manual Setup

#### Backend:
```bash
cd backend
uv venv
source .venv/bin/activate
uv sync
python create_database.py
python run.py
```

#### Frontend (new terminal):
```bash
cd frontend
npm install
npm run dev
```

## Access URLs
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Test the Application
1. Visit http://localhost:3000
2. Click "Get Started" to register
3. Login and explore the dashboard

## Stopping the Application
Press `Ctrl+C` in each terminal to stop the servers.

## Available Make Commands
- `make help` - Show all available commands
- `make setup` - Initial setup
- `make dev` - Start development servers
- `make backend` - Start only backend
- `make frontend` - Start only frontend
- `make clean` - Clean build artifacts
